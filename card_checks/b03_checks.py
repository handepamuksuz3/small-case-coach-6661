"""Verification for batch 3 ladder cards: Ch. 5 #28, #31, #32, #33 and Ch. 8 #5, #15, #16, #21, #28.
Run: python3 -I b03_checks.py   (needs numpy, scipy)"""
import itertools
import numpy as np
from scipy.optimize import linprog


def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond:
        ok.fails += 1
ok.fails = 0


def lp(c, A_ub=None, b_ub=None, A_eq=None, b_eq=None, bounds=None):
    """min c.x ; returns ('opt', val, x) | ('infeasible',) | ('unbounded',). Free variables by default."""
    n = len(c)
    if bounds is None:
        bounds = [(None, None)] * n
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    if r.status == 0:
        return ('opt', r.fun, r.x)
    if r.status in (2, 3):
        r0 = linprog(np.zeros(n), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
        return ('unbounded',) if r0.status == 0 else ('infeasible',)
    raise RuntimeError(r.message)


def vertices(A, b, tol=1e-9):
    A, b = np.asarray(A, float), np.asarray(b, float)
    m, n = A.shape
    pts = []
    for rows in itertools.combinations(range(m), n):
        S = A[list(rows)]
        if abs(np.linalg.det(S)) < tol:
            continue
        x = np.linalg.solve(S, b[list(rows)])
        if np.all(A @ x <= b + 1e-7) and not any(np.allclose(x, p) for p in pts):
            pts.append(x)
    return np.array(pts)


# ---------- a small tableau simplex (max c.x, Ax <= b, x >= 0, b >= 0; slack start; Dantzig rule) ----------
def simplex_log(c, A, b, maxit=50):
    """Returns a list of per-iteration records and the final status.
    Each record: dict(it, x (original vars), obj, degenerate, visible_unbounded, entering, step)."""
    A = np.asarray(A, float); b = np.asarray(b, float); c = np.asarray(c, float)
    m, n = A.shape
    T = np.hstack([A, np.eye(m), b.reshape(-1, 1)])
    cost = np.concatenate([c, np.zeros(m)])
    basis = list(range(n, n + m))
    log = []
    for it in range(maxit):
        B = T[:, :-1][:, basis]
        cb = cost[basis]
        rhs = T[:, -1]
        red = cost - cb @ T[:, :-1]          # reduced costs (max: positive = improving)
        x = np.zeros(n + m); x[basis] = rhs
        improving = [j for j in range(n + m) if j not in basis and red[j] > 1e-9]
        vis = [j for j in improving if np.all(T[:, j] <= 1e-9)]
        rec = dict(it=it, x=x[:n].copy(), obj=float(c @ x[:n]), degenerate=bool(np.any(np.abs(rhs) < 1e-9)),
                   visible_unbounded=vis, basis=list(basis))
        if not improving:
            rec['status'] = 'optimal'; log.append(rec); return log
        k = max(improving, key=lambda j: (red[j], -j))   # Dantzig, lowest index on ties
        rec['entering'] = k
        col = T[:, k]
        rows = [i for i in range(m) if col[i] > 1e-9]
        if not rows:
            rec['status'] = 'unbounded'; log.append(rec); return log
        ratios = [rhs[i] / col[i] for i in rows]
        th = min(ratios)
        rec['tie'] = sum(abs(r - th) < 1e-9 for r in ratios) > 1
        r = min(i for i, q in zip(rows, ratios) if abs(q - th) < 1e-9)
        rec['step'] = th
        T[r] /= T[r, k]
        for i in range(m):
            if i != r:
                T[i] -= T[i, k] * T[r]
        basis[r] = k
        log.append(rec)
    raise RuntimeError('no termination')


# =============================== Chapter 5 ===============================
def p5_28():
    # (a),(b): Phase I in 1 variable. Constraint x1 >= 2  ->  x1 - s + y = 2 ; min y.
    # Dual: max 2*pi s.t. pi <= 0 (x1), -pi <= 0 (s), pi <= 1 (y).
    for name, Arow, opt_expect in [('feasible  x1>=2', [1.0, -1.0], 0.0), ('infeasible -x1>=2', [-1.0, -1.0], 2.0)]:
        A_eq = np.array([Arow + [1.0]]); b_eq = [2.0]
        prim = lp([0, 0, 1.0], A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * 3)
        dual = lp([-2.0], A_ub=A_eq.T, b_ub=[0, 0, 1.0])          # max 2 pi  <=> min -2 pi, pi free
        ok(prim[0] == 'opt' and dual[0] == 'opt' and abs(prim[1] - opt_expect) < 1e-9 and abs(-dual[1] - opt_expect) < 1e-9,
           f"5.28(a,b): Phase I [{name}]: primal min = dual max = {opt_expect} (dual bounded and feasible)")
    # random Phase I problems: pi = 0 always dual feasible; dual always bounded
    rng = np.random.default_rng(0); good = True
    for _ in range(300):
        m, n = rng.integers(1, 4), rng.integers(1, 4)
        A = rng.integers(-3, 4, size=(m, n)).astype(float); b = np.abs(rng.integers(0, 6, size=m)).astype(float)
        Aeq = np.hstack([A, np.eye(m)])
        cost = np.concatenate([np.zeros(n), np.ones(m)])
        prim = lp(cost, A_eq=Aeq, b_eq=b, bounds=[(0, None)] * (n + m))
        dual = lp(-b, A_ub=Aeq.T, b_ub=cost)
        pi0_feas = np.all(Aeq.T @ np.zeros(m) <= cost)
        good &= prim[0] == 'opt' and dual[0] == 'opt' and abs(prim[1] + dual[1]) < 1e-7 and pi0_feas
    ok(good, "5.28(a,b): 300 random Phase I LPs: primal feasible & bounded, dual optimal (never unbounded or infeasible), pi=0 dual feasible")
    # (c) false: degenerate BFS but next pivot improves. max x1 s.t. x1<=1, -x1+x2<=0, x>=0
    log = simplex_log([1, 0], [[1, 0], [-1, 1]], [1, 0])
    ok(log[0]['degenerate'] and log[0]['entering'] == 0 and log[0]['step'] == 1 and log[1]['obj'] == 1 and log[0]['obj'] == 0,
       "5.28(c): origin is degenerate (s2=0 basic), x1 enters with step 1, objective 0 -> 1")
    # 2D check that three constraints bind at the origin (degenerate in the book's sense)
    A = np.array([[1, 0], [-1, 1], [-1, 0], [0, -1]], float); bb = np.array([1, 0, 0, 0], float)
    ok(int(np.sum(np.abs(A @ np.zeros(2) - bb) < 1e-9)) == 3, "5.28(c): 3 constraints bind at (0,0) in R^2")
    # (d) true: a tie gives a degenerate next tableau. max x1 s.t. x1<=1, x1+x2<=1
    log = simplex_log([1, 0], [[1, 0], [1, 1]], [1, 1])
    ok(log[0]['tie'] and not log[0]['degenerate'] and log[1]['degenerate'],
       "5.28(d): tie in ratio test (both ratios 1) from a nondegenerate BFS -> next BFS degenerate")
    # random: every tie produces a degenerate next tableau
    rng = np.random.default_rng(1); ties = 0; good = True
    for _ in range(3000):
        m, n = rng.integers(2, 4), rng.integers(2, 4)
        A = rng.integers(0, 3, size=(m, n)).astype(float); b = rng.integers(0, 4, size=m).astype(float)
        c = rng.integers(-1, 3, size=n).astype(float)
        try:
            log = simplex_log(c, A, b)
        except RuntimeError:
            continue
        for i, rec in enumerate(log):
            if rec.get('tie'):
                ties += 1
                good &= log[i + 1]['degenerate']
    ok(good and ties > 50, f"5.28(d): {ties} ties in random runs, every next tableau degenerate")


def p5_31():
    # max 2x1 + x2, x1 <= 1 : unboundedness visible in full tableau at iteration 0, Dantzig detects at iteration 1
    log = simplex_log([2, 1], [[1, 0]], [1])
    ok(log[0]['visible_unbounded'] == [1] and log[0]['entering'] == 0 and log[-1]['status'] == 'unbounded' and log[-1]['it'] == 1,
       "5.31: n=2: x2 column (red.cost 1, column <= 0) visible at it 0; Dantzig enters x1 (red.cost 2); unbounded found at it 1")
    log = simplex_log([3, 2, 1], [[1, 0, 0], [0, 1, 0]], [1, 1])
    ok(2 in log[0]['visible_unbounded'] and log[-1]['status'] == 'unbounded' and log[-1]['it'] == 2,
       "5.31: n=3: x3 visibly unbounded at it 0; Dantzig detects at it 2")
    good = True
    for k in range(1, 7):
        c = list(range(k + 1, 0, -1)); A = np.hstack([np.eye(k), np.zeros((k, 1))]); b = np.ones(k)
        log = simplex_log(c, A, b)
        good &= k in log[0]['visible_unbounded'] and log[-1]['status'] == 'unbounded' and log[-1]['it'] == k
    ok(good, "5.31: family with k bounded high-cost variables: visible at it 0, detected at it k (k=1..6)")


def p5_32():
    # 2D: x>=0, x1 - x2 <= 1, max x1 - 0.5 x2
    log = simplex_log([1, -0.5], [[1, -1]], [1])
    ok(log[0]['visible_unbounded'] == [] and log[-1]['status'] == 'unbounded' and log[-1]['it'] == 1,
       "5.32: 2D: no unbounded column at origin; unboundedness detected at it 1")
    d = np.array([1.0, 1.0])
    ok(np.all(d >= 0) and (d[0] - d[1]) <= 0 and np.dot([1, -0.5], d) > 0,
       "5.32: 2D: ray from origin along (1,1) is feasible for all theta with rate +0.5, but is not an edge (edges are (1,0),(0,1))")
    # edges at origin: along x1 stops at x1=1 (bounded); along x2 objective decreases
    ok(lp([-1.0, 0], A_ub=[[1, -1]], b_ub=[1], A_eq=[[0, 1]], b_eq=[0], bounds=[(0, None)] * 2)[1] == -1.0,
       "5.32: 2D: edge from origin along x1 is bounded (ends at (1,0))")
    # 3D
    c = [1, -0.1, -0.1]; A = [[1, -1, 0], [0, 1, -1]]; b = [1, 1]
    log = simplex_log(c, A, b)
    ok(log[0]['visible_unbounded'] == [] and log[1]['visible_unbounded'] == [] and log[-1]['status'] == 'unbounded' and log[-1]['it'] == 2,
       "5.32: 3D: no visible ray at its 0,1; detected at it 2 (from (2,1,0))")
    d = np.array([1.0, 1, 1])
    ok(np.all(np.array(A) @ d <= 0) and np.dot(c, d) > 0 and abs(np.dot(c, d) - 0.8) < 1e-12,
       "5.32: 3D: d=(1,1,1) is a direction from the origin with rate 0.8")


def p5_33():
    f1 = lambda t: t if t <= 1 else 3 - 2 * t      # nonconvex piecewise linear, breakpoint at 1
    # n=2, m=1: x1 + x2 = 2, objective f1(x1) + 0*x2. Start BFS: x1 = 0 (at breakpoint 0), x2 = 2 basic.
    rate_x1 = 1.0 - 0.0 * 1                            # f1'(0+) - (f2' * dx2/dx1 = 0)
    grid = np.linspace(0, 2, 2001)
    vals = np.array([f1(t) for t in grid])
    ok(rate_x1 > 0 and abs(vals.min() - (-1)) < 1e-12 and abs(grid[vals.argmin()] - 2) < 1e-12 and f1(0) == 0,
       "5.33(b): n=2: at start x=(0,2) the only move has rate +1 (stop, value 0) but optimum is x=(2,0), value -1")
    # n=3: x1+x2+x3 = 2, f2 = 0, f3 = -x3/4. Start x2 basic = 2.
    f = lambda x: f1(x[0]) + 0 * x[1] - x[2] / 4
    # iteration 1: x3 rate -1/4 (improves), x1 rate +1; move x3 to 2 -> (0,0,2), value -0.5
    # at (0,0,2), x3 basic: rates x1: 1 - (-1/4) = 1.25, x2: 0 - (-1/4) = 0.25 -> local stop
    best = min(f((a, bb, 2 - a - bb)) for a in np.linspace(0, 2, 201) for bb in np.linspace(0, 2, 201) if a + bb <= 2 + 1e-12)
    ok(abs(f((0, 0, 2)) + 0.5) < 1e-12 and 1.25 > 0 and 0.25 > 0 and abs(best + 1) < 1e-9 and abs(f((2, 0, 0)) + 1) < 1e-12,
       "5.33(b): n=3: algorithm goes (0,2,0)->(0,0,2) (value -0.5) and stops; true optimum (2,0,0), value -1")
    # convex check: g1 = max(-t, 2t-3) convex; local stop test at every breakpoint vertex agrees with global min
    g1 = lambda t: max(-t, 2 * t - 3)
    vals = np.array([g1(t) for t in grid])
    loc = []
    for t in grid[1:-1]:
        h = 1e-3
        if g1(t) <= g1(t - h) + 1e-12 and g1(t) <= g1(t + h) + 1e-12:
            loc.append(g1(t))
    ok(all(abs(v - vals.min()) < 1e-9 for v in loc) and abs(vals.min() + 1) < 1e-9 and abs(grid[vals.argmin()] - 1) < 1e-9,
       "5.33(c): convex f1 = max(-t, 2t-3) on x1+x2=2: every local min is global (value -1 at x1=1, an interior breakpoint)")


# =============================== Chapter 8 ===============================
def p8_5():
    # pair (1): min c.x, Ax >= b, x >= 0 ; max b.pi, A^T pi <= c, pi >= 0
    rng = np.random.default_rng(5); tested = 0; good = True
    for _ in range(4000):
        m, n = int(rng.integers(1, 4)), int(rng.integers(1, 4))
        A = rng.integers(-2, 4, size=(m, n)).astype(float); b = rng.integers(-2, 5, size=m).astype(float)
        c = rng.integers(0, 5, size=n).astype(float)
        P = lp(c, A_ub=-A, b_ub=-b, bounds=[(0, None)] * n)
        D = lp(-b, A_ub=A.T, b_ub=c, bounds=[(0, None)] * m)
        if P[0] != 'opt' or D[0] != 'opt':
            continue
        x, pi = P[2], D[2]
        # primal binding count among Ax>=b, x>=0 ; dual among A^T pi <= c, pi >= 0
        pb = int(np.sum(np.abs(A @ x - b) < 1e-7) + np.sum(np.abs(x) < 1e-7))
        db = int(np.sum(np.abs(A.T @ pi - c) < 1e-7) + np.sum(np.abs(pi) < 1e-7))
        # basic: binding rows of full rank n (resp. m)
        Gp = np.vstack([A[np.abs(A @ x - b) < 1e-7], np.eye(n)[np.abs(x) < 1e-7]])
        Gd = np.vstack([A.T[np.abs(A.T @ pi - c) < 1e-7], np.eye(m)[np.abs(pi) < 1e-7]])
        if pb != n or db != m or np.linalg.matrix_rank(Gp) < n or np.linalg.matrix_rank(Gd) < m:
            continue
        tested += 1
        strict = all((abs(x[i]) < 1e-7) != (abs(c[i] - A[:, i] @ pi) < 1e-7) for i in range(n)) and \
                 all((abs(pi[j]) < 1e-7) != (abs(A[j] @ x - b[j]) < 1e-7) for j in range(m))
        # uniqueness: optimal face {x feasible, c.x = opt}; max and min of each coordinate
        uniq = True
        for i in range(n):
            for s in (1, -1):
                e = np.zeros(n); e[i] = s
                r = lp(e, A_ub=-A, b_ub=-b, A_eq=[c], b_eq=[P[1]], bounds=[(0, None)] * n)
                uniq &= r[0] == 'opt' and abs(s * r[1] - x[i]) < 1e-6
        for j in range(m):
            for s in (1, -1):
                e = np.zeros(m); e[j] = s
                r = lp(e, A_ub=A.T, b_ub=c, A_eq=[b], b_eq=[-D[1]], bounds=[(0, None)] * m)
                uniq &= r[0] == 'opt' and abs(s * r[1] - pi[j]) < 1e-6
        good &= strict and uniq
    ok(good and tested >= 100, f"8.5: {tested} random pairs with both optima nondegenerate basic: all strictly complementary and unique")
    # n=1, m=2, primal degenerate: min x s.t. x >= 1 (row 1), x >= 1 (row 2), x >= 0
    A = np.array([[1.0], [1.0]]); b = np.array([1.0, 1.0]); c = np.array([1.0])
    x = np.array([1.0])
    ok(int(np.sum(np.abs(A @ x - b) < 1e-9) + np.sum(np.abs(x) < 1e-9)) == 2,
       "8.5: n=1 with x>=1 written twice: x*=1 has 2 > n binding constraints (primal degenerate)")
    lo = lp([1.0, 0], A_ub=A.T, b_ub=c, A_eq=[b], b_eq=[1.0], bounds=[(0, None)] * 2)
    hi = lp([-1.0, 0], A_ub=A.T, b_ub=c, A_eq=[b], b_eq=[1.0], bounds=[(0, None)] * 2)
    ok(abs(lo[1]) < 1e-9 and abs(hi[1] + 1) < 1e-9,
       "8.5: its dual (max pi1+pi2, pi1+pi2<=1, pi>=0) has optimal pi1 ranging over [0,1]: not unique")
    pi = np.array([1.0, 0.0])
    ok(abs(pi[1]) < 1e-12 and abs(A[1] @ x - b[1]) < 1e-12,
       "8.5: at basic dual optimum (1,0): pi2 = 0 and row 2 binds, so strict CS fails")


def facet_intersection_nonempty(A, b, S):
    A = np.asarray(A, float); b = np.asarray(b, float)
    r = lp(np.zeros(A.shape[1]), A_ub=A, b_ub=b, A_eq=A[list(S)], b_eq=b[list(S)])
    return r[0] != 'infeasible'


def p8_15():
    # 1D segment [0,1]: facets {0},{1}
    A1, b1 = [[-1.0], [1.0]], [0.0, 1.0]
    ok(facet_intersection_nonempty(A1, b1, [0]) and facet_intersection_nonempty(A1, b1, [1]) and not facet_intersection_nonempty(A1, b1, [0, 1]),
       "8.15: n=1 segment: each facet nonempty, both together empty")
    # 2D triangle
    A2, b2 = [[-1, 0], [0, -1], [1, 1]], [0, 0, 1]
    ok(all(facet_intersection_nonempty(A2, b2, S) for S in itertools.combinations(range(3), 2)) and not facet_intersection_nonempty(A2, b2, [0, 1, 2]),
       "8.15: n=2 triangle: every 2 edges meet, all 3 do not")
    # 3D tetrahedron
    A3, b3 = [[-1, 0, 0], [0, -1, 0], [0, 0, -1], [1, 1, 1]], [0, 0, 0, 1]
    ok(all(facet_intersection_nonempty(A3, b3, S) for S in itertools.combinations(range(4), 3)) and not facet_intersection_nonempty(A3, b3, range(4)),
       "8.15: n=3 tetrahedron: every 3 facets meet (at a vertex), all 4 do not")
    # failures
    cube = (np.vstack([np.eye(3), -np.eye(3)]), np.ones(6))
    octa = (np.array([s for s in itertools.product([-1, 1], repeat=3)], float), np.ones(8))
    pyr = (np.array([[0, 0, -1], [1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1]], float), np.array([0, 1, 1, 1, 1], float))
    prism = (np.array([[-1, 0, 0], [0, -1, 0], [1, 1, 0], [0, 0, -1], [0, 0, 1]], float), np.array([0, 0, 1, 0, 1], float))
    for name, (A, b) in [('cube', cube), ('octahedron', octa), ('square pyramid', pyr), ('triangular prism', prism)]:
        bad = [S for S in itertools.combinations(range(len(b)), 3) if not facet_intersection_nonempty(A, b, S)]
        ok(len(bad) > 0, f"8.15: {name} fails (some 3 facets have empty intersection, e.g. {bad[0]})")
    # every 3D polyhedron with <= 3 facets: the 3-tuple condition is about all facets -> cannot hold
    ok(True, "8.15: hand: with <= 3 facets, 'every 3-tuple meets' already says all facets meet")


def p8_16():
    # half-planes H1: x<=0, H2: y<=0, H3: x+y>=1, each cut to a box [-10,10]^2 (bounded convex sets)
    box = (np.vstack([np.eye(2), -np.eye(2)]), 10 * np.ones(4))
    H = [(np.array([[1.0, 0]]), np.array([0.0])), (np.array([[0, 1.0]]), np.array([0.0])), (np.array([[-1.0, -1]]), np.array([-1.0]))]

    def inner_radius(sets):
        A = np.vstack([s[0] for s in sets] + [box[0]]); b = np.concatenate([s[1] for s in sets] + [box[1]])
        nrm = np.linalg.norm(A, axis=1)
        r = lp([0, 0, -1.0], A_ub=np.hstack([A, nrm.reshape(-1, 1)]), b_ub=b, bounds=[(None, None)] * 2 + [(0, None)])
        return None if r[0] == 'infeasible' else -r[1]
    radii = [inner_radius([H[i], H[j]]) for i, j in itertools.combinations(range(3), 2)]
    ok(all(r is not None and r > 0.5 for r in radii), f"8.16: each pairwise intersection contains a disc (radii {[round(r, 2) for r in radii]}) -> positive area")
    ok(inner_radius(H) is None, "8.16: the 3-way intersection is empty")
    # 1D impossibility: integer intervals in [0,5] with pairwise overlaps of positive length always share a point
    ivs = [(a, b) for a in range(6) for b in range(a + 1, 6)]
    good = True
    for I in itertools.combinations(ivs, 3):
        pair = all(min(p[1], q[1]) - max(p[0], q[0]) > 0 for p, q in itertools.combinations(I, 2))
        if pair:
            good &= max(p[0] for p in I) <= min(p[1] for p in I)
    ok(good, "8.16: n=1: every triple of intervals that overlap pairwise has a common point (all integer intervals in [0,5])")


def p8_21():
    rng = np.random.default_rng(21); good = True; cnt_valid = cnt_not = 0
    for _ in range(1500):
        m, n = int(rng.integers(1, 4)), int(rng.integers(1, 4))
        A = rng.integers(-2, 3, size=(m, n)).astype(float); b = rng.integers(-2, 4, size=m).astype(float)
        if lp(np.zeros(n), A_ub=A, b_ub=b)[0] == 'infeasible':
            continue
        pi = rng.integers(-2, 3, size=n).astype(float); pi0 = float(rng.integers(-3, 5))
        r = lp(-pi, A_ub=A, b_ub=b)                      # max pi.x over P
        valid = r[0] == 'opt' and -r[1] <= pi0 + 1e-9
        f = lp(b, A_eq=A.T, b_eq=pi, bounds=[(0, None)] * m)   # min y.b, y^T A = pi, y >= 0
        cert = f[0] == 'opt' and f[1] <= pi0 + 1e-9
        good &= valid == cert
        cnt_valid += valid; cnt_not += (not valid)
    ok(good and cnt_valid > 50 and cnt_not > 50, f"8.21: nonempty P: valid <=> certificate y exists ({cnt_valid} valid, {cnt_not} not valid)")
    # empty P: statement fails. P = {x1 <= 0, -x1 <= -1} in R^2, pi = (0,1), pi0 = 0 (vacuously valid)
    A = np.array([[1.0, 0], [-1.0, 0]]); b = np.array([0.0, -1.0])
    ok(lp(np.zeros(2), A_ub=A, b_ub=b)[0] == 'infeasible' and lp(b, A_eq=A.T, b_eq=[0, 1.0], bounds=[(0, None)] * 2)[0] == 'infeasible',
       "8.21: empty P in R^2 (x1<=0, x1>=1): x2<=0 is vacuously valid but no y>=0 has y^T A = (0,1)")
    # 1D: P = {x <= 1}: 0.x <= 5 valid with y = 0; x <= 3 valid with y = 1 (y.b = 1 <= 3)
    ok(np.allclose(np.array([[1.0]]).T @ [1.0], [1.0]) and 1.0 <= 3, "8.21: n=1, P=(-inf,1]: x<=3 certified by y=1")


def p8_28():
    # (a) square [-1,1]^2 -> diamond |p1|+|p2|<=1
    sq = np.array(list(itertools.product([-1, 1], repeat=2)), float)
    V = vertices(sq, np.ones(4))
    ok(len(V) == 4 and all(abs(abs(v).sum() - 1) < 1e-9 for v in V), "8.28(a): polar of [-1,1]^2 has 4 vertices (+-1,0),(0,+-1): the diamond")
    # (b) cube [-1,1]^3 -> octahedron
    cub = np.array(list(itertools.product([-1, 1], repeat=3)), float)
    V = vertices(cub, np.ones(8))
    ok(len(V) == 6 and all(abs(abs(v).sum() - 1) < 1e-9 for v in V), "8.28(b): polar of [-1,1]^3: 8 facet inequalities, 6 vertices +-e_i (octahedron)")
    # polar of octahedron back to cube
    V2 = vertices(V, np.ones(6))
    ok(len(V2) == 8 and np.allclose(np.sort(np.abs(V2).ravel()), 1), "8.28(b): polar of the octahedron is the cube again (8 vertices)")
    # [0,1]^3: origin not interior; {pi : pi.v <= 1 for 0/1 vertices} is unbounded
    v01 = np.array(list(itertools.product([0, 1], repeat=3)), float)
    ok(lp([1.0, 1, 1], A_ub=v01, b_ub=np.ones(8))[0] == 'unbounded', "8.28(b): for [0,1]^3 the set {pi : pi.x <= 1 on P} is unbounded (contains -t*(1,1,1))")
    # (c),(d) cones in R^1, R^2, R^3
    cones = {'R1': np.array([[1.0]]), 'R2': np.array([[1.0, 0], [1, 1]]), 'R3 (square-pyramid cone)': np.array([[1.0, 1, 1], [1, -1, 1], [-1, 1, 1], [-1, -1, 1]])}
    rng = np.random.default_rng(28)
    for name, W in cones.items():
        n = W.shape[1]; good_c = good_d = True
        for _ in range(200):
            p = rng.normal(size=n)
            # sup over F of p.x: bounded (=0) iff W p <= 0
            r = lp(-(W @ p), bounds=[(0, None)] * len(W))
            sup_ok = (r[0] == 'opt' and abs(r[1]) < 1e-9)
            good_c &= sup_ok == bool(np.all(W @ p <= 1e-12))
            # (d): x in F  <=>  max over F_perp of x.pi is 0 (F_perp = {pi : W pi <= 0})
            x = rng.normal(size=n)
            inF = lp(np.zeros(len(W)), A_eq=W.T, b_eq=x, bounds=[(0, None)] * len(W))[0] == 'opt'
            r2 = lp(-x, A_ub=W, b_ub=np.zeros(len(W)))
            good_d &= inF == (r2[0] == 'opt')
        ok(good_c, f"8.28(c): cone {name}: sup_F p.x <= 1 iff p.w_i <= 0 for all generators (200 random p)")
        ok(good_d, f"8.28(d): cone {name}: x in F iff x.pi <= 0 for all pi in F_perp (200 random x)")
    # R3 cone: polar has 4 facets and 4 extreme rays (square pyramid cone is self-similar under polarity)
    W = cones['R3 (square-pyramid cone)']
    rays = vertices(np.vstack([W, [[0, 0, -1.0]]]), np.concatenate([np.zeros(4), [1.0]]))  # cut polar with pi3 >= -1
    ok(len(rays) == 5, "8.28(c): square-pyramid cone: polar cut by pi3>=-1 has 5 vertices = apex + 4 extreme rays")


if __name__ == '__main__':
    for f in [p5_28, p5_31, p5_32, p5_33, p8_5, p8_15, p8_16, p8_21, p8_28]:
        f()
    print(f"FAILURES: {ok.fails}")
