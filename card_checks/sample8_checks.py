"""Verification for the 8 sample ladder cards (Small-Case Coach v1.2).
Run: python3 -I sample8_checks.py   (needs numpy, scipy)"""
import sys, itertools, heapq
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, '/home/claude/project')
from small_case_lab import (vertices, least_angle_test, least_angle_2d_check,
                            cube_polar_report, count_TU, matching_lp_on_cycle, matching_lp_on_path)

def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: ok.fails += 1
ok.fails = 0

# ---------- Ch. 2 #32 ----------
def p2_32():
    ok(least_angle_2d_check(2000) == 0, "2.32: least-angle rule holds on 2000 random polygons")
    A = [[1,0,1],[2,2,1],[-1,0,-2],[-2,-1,2]]; c = np.array([0,1,2.])
    holds, info = least_angle_test(A, c)
    ok(not holds and info['least_angle_row'] == 0 and info['binding_rows'] == [1,2,3],
       f"2.32: tetrahedron counterexample, x*={info['x_opt']}")
    V = vertices(A, np.ones(4)); ok(len(V) == 4, "2.32: tetrahedron is bounded with 4 vertices")
    # cube: rule holds for every integer c in {-2..2}^3 with a unique closest normal
    A = np.vstack([np.eye(3), -np.eye(3)]); fails = 0
    for c in itertools.product(range(-2,3), repeat=3):
        c = np.array(c, float)
        if not c.any(): continue
        cos = A @ c / np.linalg.norm(c)
        if np.sum(np.isclose(cos, cos.max())) > 1: continue
        fails += not least_angle_test(A, c)[0]
    ok(fails == 0, "2.32: on the cube the rule never fails (integer c, unique closest normal)")

# ---------- Ch. 3 #16 ----------
def thurber(pos, d, v, bus):
    """max t s.t. t + d_i + |p_i - s|/v_i <= b_i, 0 <= s <= 3. vars (t, s)."""
    A, b = [], []
    for p, di, vi, bi in zip(pos, d, v, bus):
        A.append([1, -1/vi]); b.append(bi - di - p/vi)    # s <= p side: (p - s)/v
        A.append([1,  1/vi]); b.append(bi - di + p/vi)    # s >= p side: (s - p)/v
    r = linprog([-1, 0], A_ub=A, b_ub=b, bounds=[(None, None), (0, 3)], method='highs')
    return r.x
def p3_16():
    t, s = thurber([1.0], [20], [0.05], [60])
    ok(abs(s - 1.0) < 1e-6 and abs(t - 40) < 1e-6, f"3.16: N=1: stop at the house, t=b-d (t={t:.2f}, s={s:.2f})")
    # N=2 identical people at 0 and 3: midpoint
    t, s = thurber([0, 3], [20, 20], [0.05, 0.05], [60, 60])
    ok(abs(s - 1.5) < 1e-6, f"3.16: N=2 identical people at 0 and 3: stop at the midpoint (s={s:.3f})")
    # N=3 identical people at 0, 0.5, 3: still midpoint 1.5 (middle person irrelevant; NOT median 0.5, NOT mean 1.1667)
    t, s = thurber([0, 0.5, 3], [20]*3, [0.05]*3, [60]*3)
    ok(abs(s - 1.5) < 1e-6, f"3.16: N=3 identical people at 0, 0.5, 3: s={s:.3f} (not median 0.5, not mean 1.167)")
    # unequal data moves the stop toward the person with less slack
    t, s = thurber([0, 3], [20, 20], [0.05, 0.05], [60, 50])
    ok(s > 1.5 + 1e-6, f"3.16: less slack for the person at 3 pulls the stop toward 3 (s={s:.3f})")

# ---------- Ch. 4 #16 (and #15) ----------
def bounded_nonempty(A, b):
    A = np.asarray(A, float); n = A.shape[1]
    r = linprog(np.zeros(n), A_ub=A, b_ub=b, bounds=[(None, None)]*n, method='highs')
    if r.status == 2: return 'empty'
    for i in range(n):
        for sgn in (1, -1):
            c = np.zeros(n); c[i] = -sgn
            r = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)]*n, method='highs')
            if r.status == 3: return 'unbounded'
    return 'bounded'
def p4_16():
    rng = np.random.default_rng(0)
    # m = n constraints in R^n, nonempty -> always unbounded (random trials), n = 1,2,3
    for n in (1, 2, 3):
        res = {bounded_nonempty(rng.normal(size=(n, n)), rng.normal(size=n)) for _ in range(300)}
        ok('bounded' not in res, f"4.16: n={n}, m=n random constraints: never bounded-and-nonempty ({res})")
    # m = n+1 can be bounded: interval, triangle, tetrahedron
    ok(bounded_nonempty([[1],[-1]], [1, 1]) == 'bounded', "4.16: n=1, m=2: interval is bounded")
    ok(bounded_nonempty([[-1,0],[0,-1],[1,1]], [0,0,1]) == 'bounded', "4.16: n=2, m=3: triangle is bounded")
    ok(bounded_nonempty([[-1,0,0],[0,-1,0],[0,0,-1],[1,1,1]], [0,0,0,1]) == 'bounded', "4.16: n=3, m=4: tetrahedron bounded")
    # Sally can be truthful only with an empty polyhedron
    ok(bounded_nonempty([[1,0,0],[-1,0,0]], [0,-1]) == 'empty', "4.16: x1<=0 and x1>=1 in R^3: empty (so 'not unbounded')")
    # the reason: A d = 0 has a nonzero solution when m < n (null space dim >= n - m)
    A = rng.normal(size=(2, 3)); ok(np.linalg.matrix_rank(A) <= 2, "4.16: 2x3 matrix has a nonzero null vector")
    # George (#15): 10 distinct constraints in R^3, unbounded: x1 >= -k, k = 1..10
    A = [[-1,0,0]]*10; b = list(range(1, 11))
    ok(bounded_nonempty(A, b) == 'unbounded', "4.15: 10 distinct constraints x1 >= -k in R^3 give an unbounded set")

# ---------- Ch. 4 #53 ----------
def p4_53():
    got = [(r['cube_vertices'], r['cube_facets'], r['polar_vertices'], r['polar_facets'])
           for r in (cube_polar_report(n) for n in (1, 2, 3))]
    ok(got == [(2,2,2,2), (4,4,4,4), (8,6,6,8)], f"4.53: (cube V, cube F, polar V, polar F) for n=1,2,3: {got}")

# ---------- Ch. 5 #30 ----------
def p5_30():
    # max x1 s.t. x1 + s1 = 1, x1 + x2 + s2 = 1, all >= 0. Basis {x1, s2}: x1 = 1, s2 = 0 (degenerate).
    # z = x1 = 1 - s1, so x2 has reduced cost 0; entering x2: s2 = s1 - x2 -> step 0 (degenerate pivot).
    r = linprog([-1, 0], A_ub=[[1, 0], [1, 1]], b_ub=[1, 1], bounds=[(0, None)]*2, method='highs')
    ok(np.allclose(r.x, [1, 0]), "5.30: optimum is (1,0)")
    # uniqueness: max x1 then check no other point with x1 = 1
    for c2 in (1, -1):
        r2 = linprog([0, -c2], A_ub=[[1, 0], [1, 1]], b_ub=[1, 1], A_eq=[[1, 0]], b_eq=[1],
                     bounds=[(0, None)]*2, method='highs')
        ok(abs(r2.x[1]) < 1e-9, f"5.30: among optimal points x2 is forced to 0 (direction {c2})")
    # reduced cost of x2 in basis {x1, s2}: c_N - c_B B^-1 N
    A = np.array([[1, 0, 1, 0], [1, 1, 0, 1.]]); c = np.array([1, 0, 0, 0.])   # vars x1 x2 s1 s2 (max)
    B = [0, 3]; N = [1, 2]
    Binv = np.linalg.inv(A[:, B]); xB = Binv @ np.array([1, 1.])
    red = c[N] - c[B] @ Binv @ A[:, N]
    ok(np.allclose(xB, [1, 0]) and abs(red[0]) < 1e-12 and red[1] < 0,
       f"5.30: basis (x1,s2)=(1,0) is degenerate; reduced costs x2={red[0]:.0f}, s1={red[1]:.0f}")
    col = Binv @ A[:, 1]                 # entering x2: column in basis rows
    ok(col[1] > 0 and xB[1] == 0, "5.30: ratio test row of s2 gives step 0: degenerate pivot, same point")
    # nondegenerate case: zero reduced cost does give a second optimum (objective parallel to an edge)
    r3 = [linprog([-1, -1], A_ub=[[1, 1]], b_ub=[1], bounds=[(0, None)]*2, method='highs', options={})]
    ok(abs(-r3[0].fun - 1) < 1e-9, "5.30: max x1+x2 s.t. x1+x2<=1: optimal value 1 on a whole edge (nondegenerate vertices)")

# ---------- Ch. 11 #14 ----------
def p11_14():
    ok(count_TU(1) == (3, 3), "11.14: 1x1: 3 of 3 TU")
    ok(count_TU(2) == (73, 81), "11.14: 2x2: 73 of 81 TU (8 have |det| = 2)")

# ---------- Ch. 11 #26 ----------
def p11_26():
    res = {k: matching_lp_on_cycle(k)[:2] for k in range(3, 9)}
    ok(all((abs(lp - k/2) < 1e-9 and ip == k//2) for k, (lp, ip) in res.items()),
       "11.26: cycle C_k has LP value k/2 and integer value floor(k/2), k=3..8")
    ok(all(abs(matching_lp_on_path(k)[0] - k//2) < 1e-9 for k in range(2, 8)), "11.26: paths P_2..P_7: LP integral")
    # exhaustive: every graph on <= 3 vertices other than the triangle has an integral LP optimum value
    def lp_val(nv, edges):
        if not edges: return 0, 0
        A = np.zeros((nv, len(edges)))
        for j, (u, v) in enumerate(edges): A[u, j] = A[v, j] = 1
        r = linprog(-np.ones(len(edges)), A_ub=A, b_ub=np.ones(nv), bounds=(0, None), method='highs')
        best = max(len(S) for k in range(len(edges)+1) for S in itertools.combinations(edges, k)
                   if len({x for e in S for x in e}) == 2*len(S))
        return -r.fun, best
    bad = []
    for nv in (2, 3, 4):
        allE = list(itertools.combinations(range(nv), 2))
        for k in range(len(allE)+1):
            for E in itertools.combinations(allE, k):
                lp, ip = lp_val(nv, list(E))
                if lp > ip + 1e-9: bad.append((nv, E))
    small = [b for b in bad if b[0] <= 3]
    ok(small == [(3, ((0,1),(0,2),(1,2)))], f"11.26: on <=3 vertices the only gap graph is the triangle ({small})")
    ok(all(any(set(t) <= {x for e in E for x in e} and all(tuple(sorted(p)) in E for p in itertools.combinations(t, 2))
                for t in itertools.combinations(range(4), 3)) for _, E in bad if _ == 4),
       "11.26: every 4-vertex graph with a gap contains a triangle")

# ---------- Ch. 12 #10 ----------
def dijkstra_textbook(n, arcs, s):
    """Each node made permanent once; never revisited (the book's Dijkstra)."""
    dist = [float('inf')]*n; dist[s] = 0; perm = [False]*n
    for _ in range(n):
        u = min((i for i in range(n) if not perm[i]), key=lambda i: dist[i])
        perm[u] = True
        for (a, b, w) in arcs:
            if a == u and not perm[b] and dist[u] + w < dist[b]: dist[b] = dist[u] + w
    return dist
def bellman_ford(n, arcs, s):
    dist = [float('inf')]*n; dist[s] = 0
    for _ in range(n-1):
        for a, b, w in arcs:
            if dist[a] + w < dist[b]: dist[b] = dist[a] + w
    return dist
def p12_10():
    arcs = [(0, 1, 2), (0, 2, 3), (2, 1, -2)]      # s=0, a=1, b=2
    dj, bf = dijkstra_textbook(3, arcs, 0), bellman_ford(3, arcs, 0)
    ok(dj[1] == 2 and bf[1] == 1, f"12.10: 3 nodes: Dijkstra gives d(a)={dj[1]}, true d(a)={bf[1]}")
    # no counterexample with 2 nodes (exhaustive over arc weights -3..3)
    bad2 = 0
    for w1 in range(-3, 4):
        for w2 in range(-3, 4):
            for arcs2 in ([(0,1,w1)], [(0,1,w1),(1,0,w2)]):
                if len(arcs2) == 2 and w1 + w2 < 0: continue          # skip negative cycles
                bad2 += dijkstra_textbook(2, arcs2, 0) != bellman_ford(2, arcs2, 0)
    ok(bad2 == 0, "12.10: with 2 nodes Dijkstra is always right (no negative cycles)")

if __name__ == '__main__':
    for f in (p2_32, p3_16, p4_16, p4_53, p5_30, p11_14, p11_26, p12_10): f()
    print('\nFAILURES:', ok.fails)
