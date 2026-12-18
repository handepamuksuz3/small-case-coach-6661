"""Verification for batch 2 ladder cards (Ch. 4 #10, 26, 29, 36, 38, 40, 44, 52, 58, 72, 73, 87).
Run: python3 -I b02_checks.py   (needs numpy, scipy)"""
import itertools
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull


def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond:
        ok.fails += 1
ok.fails = 0


def lp(c, A_ub=None, b_ub=None, A_eq=None, b_eq=None, free=True):
    """min c.x ; returns ('opt', val, x) | ('infeasible',) | ('unbounded',). Variables free by default."""
    n = len(c)
    bounds = [(None, None)] * n if free else [(0, None)] * n
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    if r.status == 0:
        return ('opt', r.fun, r.x)
    if r.status == 2:
        # HiGHS can report 'infeasible' for some unbounded LPs: re-check feasibility with zero objective
        r0 = linprog(np.zeros(n), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
        return ('unbounded',) if r0.status == 0 else ('infeasible',)
    if r.status == 3:
        return ('unbounded',)
    raise RuntimeError(r.message)


def feasible(A, b):
    A = np.asarray(A, float)
    return lp(np.zeros(A.shape[1]), A, b)[0] != 'infeasible'


def vertices(A, b, tol=1e-9):
    """Extreme points of {x : Ax <= b} (Prop. 4.4.2: n independent binding rows)."""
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


def in_hull(points, p):
    """Is p a convex combination of the given points? (LP feasibility)"""
    P = np.asarray(points, float)
    k = len(P)
    A_eq = np.vstack([P.T, np.ones((1, k))])
    b_eq = np.concatenate([p, [1.0]])
    r = linprog(np.zeros(k), A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * k, method='highs')
    return r.status == 0


def min_caratheodory(V, p):
    """Smallest number of points of V whose convex hull contains p."""
    for k in range(1, len(V) + 1):
        for S in itertools.combinations(range(len(V)), k):
            if in_hull(V[list(S)], p):
                return k
    return None


# ---------- Ch. 4 #10 ----------
def p10():
    # P = [0, inf) written as -x <= 0 ; Q = [0, 1]
    VP = vertices([[-1.0]], [0.0])
    VQ = vertices([[-1.0], [1.0]], [0.0, 1.0])
    sub = all(any(np.allclose(v, w) for w in VQ) for v in VP)
    ok(sub and len(VP) == 1 and len(VQ) == 2,
       "4.10: ext([0,inf)) = {0} is contained in ext([0,1]) = {0,1}")
    ok(feasible([[-1.0], [1.0]], [-2.0, 2.0]) and not feasible([[-1.0], [1.0], [1.0]], [-2.0, 2.0, 1.0]),
       "4.10: x=2 lies in P=[0,inf) but not in Q=[0,1], so P is not inside Q")
    # P = R^1 (constraint 0x <= 1) has no extreme points at all: vacuous inclusion
    ok(len(vertices([[0.0]], [1.0])) == 0, "4.10: P = R^1 has no extreme points (vacuous case)")
    # polytope version (#8) holds in 1D: P=[a,b] with endpoints extreme pts of Q=[c,d] => P inside Q
    bad = 0
    for a, b_, c, d in itertools.product(range(-2, 3), repeat=4):
        if a <= b_ and c <= d and {a, b_} <= {c, d} and not (c <= a and b_ <= d):
            bad += 1
    ok(bad == 0, "4.10: for intervals (1D polytopes) ext(P) in ext(Q) always gives P inside Q (#8)")


# ---------- Ch. 4 #26 ----------
def p26():
    # (a) P = {x2 >= x1, x2 >= -x1}; c = (0,1); unique minimizer (0,0)
    A = np.array([[1.0, -1.0], [-1.0, -1.0]]); b = np.zeros(2)
    r = lp([0, 1], A, b)
    vals = [lp([0, 1], A, b, A_eq=[[1, 0]], b_eq=[t])[1] for t in [-2, -0.5, 0.5, 2]]
    ok(r[0] == 'opt' and abs(r[1]) < 1e-9 and all(v > 0.4 for v in vals),
       "4.26a: over the cone x2>=|x1|, min x2 = 0 only at (0,0); fixing x1=t != 0 gives value |t| > 0")
    proj_R = all(feasible(np.vstack([A, [[1, 0], [-1, 0]]]), np.concatenate([b, [t, -t]])) for t in [-1e4, -1, 0, 3, 1e4])
    ok(proj_R, "4.26a: projection of that cone onto x1 is all of R (c'=0, so every point minimizes)")
    # sharper variant: triangle (0,0), (-1,2), (1,-2), c = (1,1)
    V = np.array([[0, 0], [-1, 2], [1, -2]], float); c = np.array([1.0, 1.0])
    vals = V @ c
    ok(np.argmin(vals) == 2 and sorted(vals)[0] < sorted(vals)[1],
       "4.26a: triangle (0,0),(-1,2),(1,-2), c=(1,1): unique minimizer y=(1,-2)")
    ok(V[:, 0].min() == -1 and V[2, 0] == 1,
       "4.26a: projection is [-1,1], c'=1 is minimized at -1, but y projects to 1")
    # (b) P = {x1 >= 0} in R^2, projection onto x1 is [0, inf), y'=0 unique min of c'=1
    A = np.array([[-1.0, 0.0]]); b = np.array([0.0])
    unb = all(lp([1, c2], A, b)[0] == 'unbounded' for c2 in [-1, -0.1, 0.1, 1, 5])
    ok(unb, "4.26b: on the halfplane x1>=0, c=(1,c2) with c2 != 0 is unbounded below")
    r = lp([1, 0], A, b)
    ok(r[0] == 'opt' and abs(r[1]) < 1e-9 and abs(1 * 0 + 0 * 7) < 1e-12,
       "4.26b: c=(1,0) has min 0, attained at (0,0) and at (0,7): not unique")


# ---------- Ch. 4 #29 ----------
def p29():
    # n = 1, no zero rows, m <= 3: whenever some d != 0 has Ad >= 0, {Ax >= b} is nonempty
    vals = [-2, -1, 1, 2]; bvals = [-2, -1, 0, 1, 2]; bad = 0; cnt = 0
    for m in (1, 2, 3):
        for a in itertools.product(vals, repeat=m):
            for bb in itertools.product(bvals, repeat=m):
                a_ = np.array(a, float)
                has_d = np.all(a_ >= 0) or np.all(a_ <= 0)
                if has_d:
                    cnt += 1
                    if not feasible(-a_.reshape(-1, 1), -np.array(bb, float)):
                        bad += 1
    ok(bad == 0, f"4.29: n=1 with no zero row: Ad>=0 for some d!=0 always means P nonempty ({cnt} systems)")
    # n = 1 with a zero row: 0 x >= 1 is empty, and d = 1 gives 0 >= 0
    ok(not feasible([[-0.0]], [-1.0]), "4.29: n=1 zero-row example 0x>=1 is empty while A*1 = 0 >= 0")
    # n = 2: x1 >= 1, -x1 >= 0 ; d = (0,1)
    A = np.array([[1.0, 0.0], [-1.0, 0.0]]); b = np.array([1.0, 0.0])
    ok(not feasible(-A, -b) and np.all(A @ np.array([0, 1.0]) >= 0),
       "4.29: n=2 example x1>=1, -x1>=0 is empty, yet d=(0,1) has Ad=0>=0")


# ---------- Ch. 4 #36 ----------
def count_separating(A, b, t, angles):
    """Count unit pi (2D, given angles) with sup_P pi.s < pi.t or inf_P pi.s > pi.t (strict separation)."""
    fwd = rev = 0
    for th in angles:
        pi = np.array([np.cos(th), np.sin(th)])
        lo = lp(pi, A, b)
        if lo[0] == 'opt' and lo[1] > pi @ t + 1e-9:
            fwd += 1
        hi = lp(-pi, A, b)
        if hi[0] == 'opt' and -hi[1] < pi @ t - 1e-9:
            rev += 1
    return fwd, rev


def p36():
    # n = 1: only unit vectors are +1, -1 ; P = [0, inf), t = -1
    A1 = np.array([[-1.0]]); b1 = np.array([0.0])
    seps = [pi for pi in (1.0, -1.0) if lp([pi], A1, b1)[0] == 'opt' and lp([pi], A1, b1)[1] > pi * -1]
    ok(seps == [1.0], "4.36: n=1, P=[0,inf), t=-1: of the two unit vectors only pi=+1 separates")
    # n = 2: halfplane P = {s1 >= 0}, t = (-1, 0)
    A = np.array([[-1.0, 0.0]]); b = np.array([0.0]); t = np.array([-1.0, 0.0])
    angles = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    fwd, rev = count_separating(A, b, t, angles)
    ok(fwd == 1 and rev == 1,
       f"4.36: n=2 halfplane: among 720 unit directions only pi=(1,0) separates (and -pi with sides swapped): {fwd},{rev}")
    # n = 3 halfspace: random unit pi never separate, pi = e1 does
    rng = np.random.default_rng(0)
    A3 = np.array([[-1.0, 0, 0]]); b3 = np.array([0.0]); t3 = np.array([-1.0, 0, 0])
    hits = 0
    for _ in range(300):
        pi = rng.normal(size=3); pi /= np.linalg.norm(pi)
        r = lp(pi, A3, b3)
        if r[0] == 'opt' and r[1] > pi @ t3:
            hits += 1
    ok(hits == 0 and lp([1, 0, 0], A3, b3)[1] > -1,
       "4.36: n=3 halfspace: 300 random unit pi never separate; pi=e1 does")
    # contrast (#75): pointed P = quadrant, t = (-1,-1): a whole arc of pi separates
    Aq = -np.eye(2); bq = np.zeros(2); tq = np.array([-1.0, -1.0])
    fwd, _ = count_separating(Aq, bq, tq, angles)
    ok(fwd > 100, f"4.36/75: quadrant (pointed), t=(-1,-1): {fwd} of 720 sampled unit pi separate")


# ---------- Ch. 4 #38 ----------
def p38():
    # (a) P = {x1 = 0, x2 >= 0}: direction (0,1); Q = proj onto x1 = {0}
    A = np.array([[1.0, 0], [-1.0, 0], [0, -1.0]]); b = np.zeros(3)
    lo, hi = lp([1, 0], A, b), lp([-1, 0], A, b)
    ok(lo[1] == 0 and -hi[1] == 0 and np.all(A @ np.array([0, 1.0]) <= 0),
       "4.38a: ray P={x1=0,x2>=0} has direction (0,1); projection onto x1 is {0}, no nonzero direction")
    # (c) P = line {x1 = 0}: projection {0}
    A = np.array([[1.0, 0], [-1.0, 0]]); b = np.zeros(2)
    ok(lp([1, 0], A, b)[1] == 0 and lp([-1, 0], A, b)[1] == 0,
       "4.38c: line P={x1=0} projects onto x1 as the point {0} (no line)")
    # (d) P = {x2 >= |x1|}: no line (rank 2, Ad=0 => d=0); projection onto x1 is R
    A = np.array([[1.0, -1.0], [-1.0, -1.0]]); b = np.zeros(2)
    ok(np.linalg.matrix_rank(A) == 2 and
       all(feasible(np.vstack([A, [[1, 0], [-1, 0]]]), [0, 0, t, -t]) for t in [-1e5, -3, 0, 3, 1e5]),
       "4.38d: cone x2>=|x1| contains no line but its projection onto x1 is all of R")
    # 3D rung: P = {x3 >= |x1|+|x2|} (4 constraints), projection onto (x1,x2) is R^2
    A3 = np.array([[s1, s2, -1.0] for s1 in (1, -1) for s2 in (1, -1)]); b3 = np.zeros(4)
    allR2 = all(feasible(np.vstack([A3, [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]]]),
                         [0, 0, 0, 0, u, -u, v, -v]) for u, v in [(1e4, -1e4), (-7, 3), (0, 0)])
    ok(np.linalg.matrix_rank(A3) == 3 and allR2,
       "4.38d: 3D rung: x3>=|x1|+|x2| is pointed but projects onto (x1,x2) as R^2")
    # (b) sanity: projection of the cone in (d) has direction; P has direction (0,1)
    ok(np.all(np.array([[1.0, -1.0], [-1.0, -1.0]]) @ np.array([0, 1.0]) <= 0),
       "4.38b: example check: the cone in (d) has the nonzero direction (0,1)")


# ---------- Ch. 4 #40 ----------
PYR_A = np.array([[1.0, 0, 1], [-1.0, 0, 1], [0, 1.0, 1], [0, -1.0, 1], [0, 0, -1.0]])
PYR_b = np.array([1.0, 1, 1, 1, 0])


def p40():
    V = vertices(PYR_A, PYR_b)
    apex = np.array([0, 0, 1.0])
    binding = np.where(np.abs(PYR_A @ apex - PYR_b) < 1e-9)[0]
    ok(len(V) == 5 and list(binding) == [0, 1, 2, 3] and np.linalg.matrix_rank(PYR_A[binding]) == 3,
       "4.40: square pyramid has 5 vertices; apex (0,0,1) has 4 binding rows (degenerate), rank 3")
    ok(all(np.linalg.matrix_rank(PYR_A[list(J)]) == 3 for J in itertools.combinations(binding, 3)),
       "4.40f: every 3 of the 4 binding rows are linearly independent (hypothesis of (f) holds)")
    c = np.array([0, 0, 1.0])
    ok(np.allclose(PYR_A[binding].sum(axis=0) / 4, c), "4.40e: c=(0,0,1) = sum of the 4 binding rows / 4 (all alpha=1/4>0)")
    vals = V @ c
    ok(np.sum(np.abs(vals - vals.max()) < 1e-9) == 1 and np.allclose(V[np.argmax(vals)], apex),
       "4.40: c=(0,0,1) has the apex as unique maximizer, so c is in C°(apex)")
    in_some = False
    for J in itertools.combinations(binding, 3):
        alpha = np.linalg.solve(PYR_A[list(J)].T, c)
        if np.all(alpha > 1e-9):
            in_some = True
    ok(not in_some, "4.40f: c=(0,0,1) is in none of the 4 open cones of 3 binding rows => (f) FALSE in 3D")
    # (e) holds on the pyramid: random strictly positive combinations are unique maximizers
    rng = np.random.default_rng(1); good = True
    for _ in range(200):
        cc = rng.uniform(0.01, 1, size=4) @ PYR_A[binding]
        vv = V @ cc
        if not (np.argmax(vv) == np.argmin(np.linalg.norm(V - apex, axis=1)) and np.sort(vv)[-1] - np.sort(vv)[-2] > 1e-9):
            good = False
    ok(good, "4.40e: 200 random strictly positive combinations of the 4 rows: apex is always the unique maximizer")
    # boundary of the cone: c = a1 + a3 (adjacent faces) ties apex with base corner (1,1,0)
    cb = PYR_A[0] + PYR_A[2]
    ok(abs(cb @ apex - cb @ np.array([1, 1, 0.0])) < 1e-12 and abs(cb @ apex - (V @ cb).max()) < 1e-12,
       "4.40c: c=a1+a3 (boundary of C(apex)): apex and (1,1,0) both maximize, not unique")
    # 2D: degenerate vertex with 3 binding rows, every pair independent; union of pair-cones covers C°
    rng = np.random.default_rng(2); bad2 = 0
    for _ in range(300):
        th = np.sort(rng.uniform(0.1, np.pi - 0.1, size=3))
        N = np.c_[np.cos(th), np.sin(th)]
        cc = rng.uniform(0.01, 1, size=3) @ N
        cover = False
        for J in itertools.combinations(range(3), 2):
            al = np.linalg.solve(N[list(J)].T, cc)
            if np.all(al > 0):
                cover = True
        bad2 += (not cover)
    ok(bad2 == 0, "4.40f: 2D, 300 random degenerate vertices (3 normals): every c in the open cone lies in some open pair-cone")


# ---------- Ch. 4 #44 ----------
def p44():
    # S = {(x1,x2): x2 in {0,1}} (two parallel lines): direction (1,0), not convex
    inS = lambda p: abs(p[1]) < 1e-12 or abs(p[1] - 1) < 1e-12
    rng = np.random.default_rng(3)
    dir_ok = all(inS(np.array([u, w]) + th * np.array([1.0, 0])) for u in rng.normal(size=20) for w in (0.0, 1.0)
                 for th in (0, 0.3, 5, 1e3))
    ok(dir_ok and inS((0, 0)) and inS((0, 1)) and not inS((0, 0.5)),
       "4.44: two parallel lines: (1,0) is a direction, but the midpoint of (0,0),(0,1) is outside: not convex")
    # set of directions of that S: d with d2 != 0 fails
    ok(not inS(np.array([0, 0]) + 0.5 * np.array([1.0, 1.0])), "4.44: (1,1) is not a direction of that S")


# ---------- Ch. 4 #52 ----------
def p52():
    # without x>=0: F = {x <= 0} unbounded but every max x_k is 0
    for n in (1, 2, 3):
        A = np.eye(n); b = np.zeros(n)
        unb = lp(np.ones(n), A, b)[0] == 'unbounded'       # min sum x unbounded => F unbounded
        maxes = [lp(-np.eye(n)[k], A, b) for k in range(n)]
        ok(unb and all(r[0] == 'opt' and abs(r[1]) < 1e-9 for r in maxes),
           f"4.52: n={n}, F={{x<=0}} (no x>=0): F unbounded, yet max x_k = 0 for every k")
    # with x >= 0: random F; F unbounded <=> max sum x unbounded <=> some max x_k unbounded
    rng = np.random.default_rng(4); bad = 0; unbcount = 0
    for n in (1, 2, 3):
        for _ in range(150):
            m = rng.integers(1, 4)
            A = rng.integers(-3, 4, size=(m, n)).astype(float); b = rng.integers(0, 5, size=m).astype(float)
            s = lp(-np.ones(n), A, b, free=False)[0] == 'unbounded'
            some = any(lp(-np.eye(n)[k], A, b, free=False)[0] == 'unbounded' for k in range(n))
            unbcount += s
            bad += (s != some)
    ok(bad == 0, f"4.52: with x>=0, 450 random F (n=1,2,3): max sum x unbounded iff some max x_k unbounded ({unbcount} unbounded)")


# ---------- Ch. 4 #58 ----------
def facet_count(V):
    H = ConvexHull(V)
    eqs = np.round(H.equations / np.abs(H.equations[:, -1:]).clip(1e-12), 8)
    return len({tuple(e) for e in eqs})


def p58():
    # (b) cross-polytope: 2n vertices, 2^n facets
    res = {1: (2, 2)}
    for n in (2, 3, 4):
        V = np.vstack([np.eye(n), -np.eye(n)])
        res[n] = (len(V), facet_count(V))
    ok(all(res[n] == (2 * n, 2 ** n) for n in (1, 2, 3, 4)),
       f"4.58b: cross-polytope (vertices, facets) for n=1..4: {res} -> tie at n=1,2; 6<8 at n=3; 8<16 at n=4")
    # (a) cone over the cube K = {(x,t): 0 <= x_i <= t}: 2n constraints, 2^n extreme rays
    out = {}
    for n in (1, 2, 3, 4):
        d = n + 1
        A = []
        for i in range(n):
            r = np.zeros(d); r[i] = -1; A.append(r)            # -x_i <= 0
            r = np.zeros(d); r[i] = 1; r[-1] = -1; A.append(r)  # x_i - t <= 0
        A = np.array(A)
        rays = []
        for S in itertools.combinations(range(len(A)), d - 1):
            M = A[list(S)]
            if np.linalg.matrix_rank(M) != d - 1:
                continue
            _, _, Vt = np.linalg.svd(M); r = Vt[-1]
            for s in (r, -r):
                if np.all(A @ s <= 1e-9):
                    s = s / np.abs(s).max()
                    if not any(np.allclose(s, q) for q in rays):
                        rays.append(s)
        out[n] = (len(A), len(rays))
    ok(all(out[n] == (2 * n, 2 ** n) for n in out),
       f"4.58a: cone over cube (constraints, extreme rays) n=1..4: {out}")


# ---------- Ch. 4 #72 ----------
def p72():
    exs = {1: ([[1.0], [-1.0]], [0.0, -1.0]),                       # x<=0, x>=1
           2: ([[-1.0, 0], [0, -1.0], [1.0, 1.0]], [0, 0, -1.0]),   # x>=0, x1+x2<=-1
           3: ([[-1.0, 0, 0], [0, -1.0, 0], [0, 0, -1.0], [1.0, 1, 1]], [0, 0, 0, -1.0])}
    for n, (A, b) in exs.items():
        A = np.array(A); b = np.array(b)
        subs_ok = all(feasible(A[list(S)], b[list(S)]) for S in itertools.combinations(range(n + 1), n))
        ok(subs_ok and not feasible(A, b),
           f"4.72: n={n}: {n+1} inequalities, every {n} of them feasible, all {n+1} together infeasible")
    rng = np.random.default_rng(5); bad = 0; inf_cnt = 0
    for n in (1, 2, 3):
        for _ in range(60):
            m = n + 3
            A = rng.normal(size=(m, n)); b = rng.normal(size=m) - 0.5
            if feasible(A, b):
                continue
            inf_cnt += 1
            if not any(not feasible(A[list(S)], b[list(S)]) for S in itertools.combinations(range(m), n + 1)):
                bad += 1
    ok(bad == 0 and inf_cnt > 20,
       f"4.72: {inf_cnt} random infeasible systems (n=1,2,3, m=n+3): each has an infeasible subset of n+1 rows")


# ---------- Ch. 4 #73 ----------
def p73():
    sq = np.array(list(itertools.product([0.0, 1.0], repeat=2)))
    ok(min_caratheodory(sq, np.array([0.5, 0.5])) == 2 and min_caratheodory(sq, np.array([0.2, 0.3])) == 3,
       "4.73: square: centre needs 2 vertices, (0.2,0.3) needs 3 = n+1")
    cube = np.array(list(itertools.product([0.0, 1.0], repeat=3)))
    ok(min_caratheodory(cube, np.array([0.5, 0.5, 0.5])) == 2 and min_caratheodory(cube, np.array([0.25, 0.25, 0.25])) == 2,
       "4.73: cube: centre and (1/4,1/4,1/4) need only 2 vertices (both on the main diagonal)")
    ok(min_caratheodory(cube, np.array([0.1, 0.2, 0.3])) == 3,
       "4.73: cube: (0.1,0.2,0.3) needs 3 vertices")
    ok(min_caratheodory(cube, np.array([0.1, 0.25, 0.45])) == 4,
       "4.73: cube: (0.1,0.25,0.45) needs 4 = n+1 vertices")
    rng = np.random.default_rng(6)
    ok(all(min_caratheodory(cube, p) <= 4 for p in rng.uniform(size=(40, 3))),
       "4.73: 40 random points of the cube: each is a convex combination of at most 4 vertices")
    # (b) quadrant: vertex 0, rays e1, e2 ; (1,1) needs the vertex and both rays (3 = n+1 generators)
    p = np.array([1.0, 1.0])
    one_ray = any(np.all(p - 0 == lam * r) for r in (np.array([1.0, 0]), np.array([0, 1.0])) for lam in [1.0])
    ok(not one_ray and np.allclose(0 + 1 * np.array([1.0, 0]) + 1 * np.array([0, 1.0]), p),
       "4.73b: quadrant: (1,1) = vertex 0 + e1 + e2; vertex + one extreme ray only reaches the axes")


# ---------- Ch. 4 #87 ----------
def vertex_facet_degree(P):
    H = ConvexHull(P)
    deg = {v: 0 for v in H.vertices}
    for simplex in H.simplices:
        for v in simplex:
            deg[v] += 1
    return H, deg


def p87():
    rng = np.random.default_rng(7)
    for m in (4, 5, 6):
        all_deg3 = True; degen = 0; trials = 2000
        for _ in range(trials):
            P = rng.normal(size=(m, 3))
            H, deg = vertex_facet_degree(P)
            if max(deg.values()) > 3:
                degen += 1
        frac = degen / trials
        if m == 4:
            ok(degen == 0, "4.87: m=4 Gaussian points in R^3: always a tetrahedron, no vertex on >3 facets (2000 trials)")
        else:
            ok(frac > 0.05, f"4.87: m={m} Gaussian points in R^3: degenerate hull in {frac:.1%} of 2000 trials (>0)")
    # whenever the hull has >= 5 vertices it is degenerate (average facet-degree 6 - 12/V > 3)
    bad = 0
    for _ in range(2000):
        P = rng.normal(size=(6, 3))
        H, deg = vertex_facet_degree(P)
        if len(H.vertices) >= 5 and max(deg.values()) <= 3:
            bad += 1
    ok(bad == 0, "4.87: every sampled hull with >= 5 vertices had a vertex on >= 4 facets")
    # 2D: every vertex of a random polygon lies on exactly 2 edges
    good = True
    for _ in range(500):
        H = ConvexHull(rng.normal(size=(8, 2)))
        cnt = np.bincount(H.simplices.ravel())
        if not np.all(cnt[H.vertices] == 2):
            good = False
    ok(good, "4.87: 2D: random polygons never degenerate (each vertex on exactly 2 edges)")
    # part 1: A with a repeated row and a zero row, Gaussian b: no point has > n binding rows
    bad = 0
    for _ in range(300):
        A = rng.normal(size=(5, 2)); A[1] = A[0]; A[4] = 0
        b = rng.normal(size=5)
        for S in itertools.combinations(range(5), 2):
            M = A[list(S)]
            if abs(np.linalg.det(M)) < 1e-9:
                continue
            x = np.linalg.solve(M, b[list(S)])
            if np.sum(np.abs(A @ x - b) < 1e-9) > 2:
                bad += 1
    ok(bad == 0, "4.87: n=2, A with repeated and zero rows, 300 Gaussian b: no basic solution has 3 binding rows")


if __name__ == '__main__':
    for f in (p10, p26, p29, p36, p38, p40, p44, p52, p58, p72, p73, p87):
        f()
    print(f"FAILURES: {ok.fails}")
