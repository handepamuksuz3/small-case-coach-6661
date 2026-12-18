"""Verification for batch 6 ladder cards:
Ch. 1 #13, #16, #19, #23, #27 and Ch. 6 #8, #13, #15, #24, #27.
Run: python3 -I b06_checks.py   (needs numpy, scipy; about 30 s)"""
import itertools
import math
import random
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull


def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond:
        ok.fails += 1
ok.fails = 0


# ===================================================================== helpers
# Tableau for  min c.x  s.t.  A x >= b, x >= 0, written as rows  -A x + s = -b
# (the book's Section 6.2 set-up: multiply by -1, add slacks; slack basis).
# We store reduced costs d_j >= 0 (the book's row 0 holds -d_j).
def make(A, b, c):
    m, n = len(A), len(A[0])
    T = [[F(-A[i][j]) for j in range(n)] + [F(int(i == k)) for k in range(m)]
         for i in range(m)]
    return dict(T=T, rhs=[F(-bi) for bi in b], d=[F(cj) for cj in c] + [F(0)] * m,
                basis=[n + i for i in range(m)])


def make_eq(A, b, c, basis):
    """min c.x s.t. A x = b (x >= 0) with a given starting basis (canonical)."""
    m = len(A)
    t = dict(T=[[F(v) for v in row] for row in A], rhs=[F(v) for v in b],
             d=[F(v) for v in c], basis=[None] * m)
    for r, s in enumerate(basis):
        pivot(t, r, s)
    return t


def pivot(t, r, s):
    T, rhs = t['T'], t['rhs']
    p = T[r][s]
    T[r] = [v / p for v in T[r]]
    rhs[r] /= p
    for i in range(len(T)):
        if i != r and T[i][s] != 0:
            f = T[i][s]
            T[i] = [a - f * q for a, q in zip(T[i], T[r])]
            rhs[i] -= f * rhs[r]
    f = t['d'][s]
    t['d'] = [a - f * q for a, q in zip(t['d'], T[r])]
    t['basis'][r] = s


def dual_simplex(t, maxit=200, rule='most_negative'):
    """Leaving: basic var with negative value (most negative, or smallest index
    if rule='bland'); entering: min ratio d_j/|T_rj| over T_rj < 0, ties ->
    smallest index. Returns (status, trace of (entering, leaving))."""
    trace = []
    for _ in range(maxit):
        neg = [i for i in range(len(t['rhs'])) if t['rhs'][i] < 0]
        if not neg:
            return 'optimal', trace
        if rule == 'bland':
            r = min(neg, key=lambda i: t['basis'][i])
        else:
            r = min(neg, key=lambda i: (t['rhs'][i], t['basis'][i]))
        cand = [j for j in range(len(t['d'])) if t['T'][r][j] < 0]
        if not cand:
            return ('infeasible', r), trace
        s = min(cand, key=lambda j: (t['d'][j] / -t['T'][r][j], j))
        trace.append((s, t['basis'][r]))
        pivot(t, r, s)
    return 'maxit', trace


def primal_simplex(t, maxit=200):
    """min form; entering: most negative reduced cost (Dantzig), ties smallest
    index; leaving: min ratio, ties smallest basic index."""
    trace = []
    for _ in range(maxit):
        neg = [j for j in range(len(t['d'])) if t['d'][j] < 0]
        if not neg:
            return 'optimal', trace
        s = min(neg, key=lambda j: (t['d'][j], j))
        rows = [i for i in range(len(t['T'])) if t['T'][i][s] > 0]
        if not rows:
            return 'unbounded', trace
        r = min(rows, key=lambda i: (t['rhs'][i] / t['T'][i][s], t['basis'][i]))
        trace.append((s, t['basis'][r]))
        pivot(t, r, s)
    return 'maxit', trace


def lp_status(c, A_ub=None, b_ub=None, A_eq=None, b_eq=None, bounds=None):
    return linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                   bounds=bounds, method='highs')


def dual_opt_range(A, b, c):
    """Dual of min c.x, Ax >= b, x >= 0:  max b.pi, A^T pi <= c, pi >= 0.
    Returns (value, list of (min, max) of each pi_k over the optimal face)."""
    A, b, c = (np.array(v, float) for v in (A, b, c))
    m = len(b)
    r = lp_status(-b, A_ub=A.T, b_ub=c, bounds=[(0, None)] * m)
    v = -r.fun
    rng = []
    for k in range(m):
        lohi = []
        for sgn in (1, -1):
            e = np.zeros(m); e[k] = sgn
            rr = lp_status(e, A_ub=np.vstack([A.T, -b]), b_ub=np.r_[c, -v + 1e-9],
                           bounds=[(0, None)] * m)
            lohi.append(None if rr.status != 0 else sgn * rr.fun)
        rng.append(tuple(lohi))
    return v, rng


# ===================================================================== Ch. 1
def c1p13():
    rng = np.random.default_rng(13)
    shapes = [(1, 1, 1, 1), (1, 2, 1, 1), (2, 2, 2, 2), (2, 3, 1, 2), (3, 3, 3, 3), (1, 3, 2, 4)]
    allok = True
    for (p, q, r, s) in shapes:
        for _ in range(50):
            A = rng.integers(-5, 6, (p, q)); B = rng.integers(-5, 6, (q, r)); C = rng.integers(-5, 6, (r, s))
            # entry (i,l) as a double sum, both orders of summation
            S1 = np.array([[sum(sum(A[i, j] * B[j, k] for j in range(q)) * C[k, l] for k in range(r))
                            for l in range(s)] for i in range(p)])
            S2 = np.array([[sum(A[i, j] * sum(B[j, k] * C[k, l] for k in range(r)) for j in range(q))
                            for l in range(s)] for i in range(p)])
            allok &= np.array_equal((A @ B) @ C, A @ (B @ C)) and np.array_equal(S1, S2) \
                and np.array_equal(S1, (A @ B) @ C)
    ok(allok, 'C1#13 (AB)C = A(BC) and the two summation orders agree on 300 random integer cases, shapes 1x1 .. 3x3 and non-square')
    A = np.array([[0, 1], [0, 0]]); B = np.array([[0, 0], [1, 0]])
    ok(not np.array_equal(A @ B, B @ A), 'C1#13 2x2 matrices need not commute (AB != BA), so 1x1 (where they do) is not enough')


def c1p16():
    # (a) max x^2, x >= -10: objective at x = 10^k grows without bound
    ok(all((10 ** k) ** 2 > 10 ** (2 * k) - 1 for k in range(1, 6)) and (-10) + 10 >= 0,
       'C1#16a feasible (x=-10 ok) and x=10^k gives x^2=10^(2k): unbounded')
    # (b) integers with 5 <= x^2 <= 8
    ok([x for x in range(-100, 101) if 5 <= x * x <= 8] == [], 'C1#16b no integer x with 5 <= x^2 <= 8 (2^2=4, 3^2=9): infeasible')
    # (c) min sin n, n >= 0 integer: approaches -1, never attains it
    vals = [math.sin(n) for n in range(0, 200001)]
    mn = min(vals)
    ok(-1 < mn < -0.9999999 and math.sin(11) < -0.99999,
       f'C1#16c min sin n over n<=2e5 is -1 + {1 + mn:.1e} > -1 (sin 11 = {math.sin(11):.6f}); inf -1 is not attained')
    # (d) n = 0 gives |sin 0| = 0
    ok(math.sin(0) == 0, 'C1#16d x=0 is feasible with |sin 0| = 0: optimal')
    # (e) x >= 1: values positive and shrinking toward 0
    best = []
    m = 1
    for n in range(1, 200001):
        v = abs(math.sin(n))
        if v < m:
            m = v; best.append((n, v))
    ok(all(v > 0 for _, v in best) and best[-1][1] < 2e-5 and (355, abs(math.sin(355))) in best,
       f'C1#16e record lows of |sin n|, n>=1: ..., n=355 ({abs(math.sin(355)):.2e}), ..., n={best[-1][0]} ({best[-1][1]:.1e}); positive but -> 0: no optimum')
    # (f) max x^4, |x| >= 2: unbounded;  (g) min x^3, |x| >= 1: x=-k gives -k^3
    ok(all(abs(x) >= 2 and x ** 4 >= 16 for x in (2, -2, 10, -100)) and (-100) ** 3 < -1e5,
       'C1#16f/g x=+-2,10,-100 feasible for (f), x^4 grows; x=-100 feasible for (g) with x^3=-1e6: both unbounded')


def c1p19():
    s2 = math.sqrt(2)
    # f(x) = |sqrt2 - x1/(x2+1/4)| = |sqrt2 - 4x1/(4x2+1)|; best x1 for each x2
    table = {}
    for x2 in range(-3, 4):
        q = 4 * x2 + 1
        x1 = round(s2 * q / 4)
        cands = [x1 - 1, x1, x1 + 1]
        v, x1b = min((abs(s2 - 4 * a / q), a) for a in cands)
        table[x2] = (x1b, v)
    ok(table[0] == (0, s2) and table[1][0] == 2 and abs(table[1][1] - abs(s2 - 1.6)) < 1e-12,
       f'C1#19 small cases: x2=0 best f={table[0][1]:.4f} (x1=0); x2=1 best x1=2, f={table[1][1]:.4f}; x2=-1 best f={table[-1][1]:.4f}')
    # never zero: 4x1/(4x2+1) = sqrt2 would need 16 x1^2 = 2 (4x2+1)^2, i.e. 8x1^2 = odd: impossible
    ok(all(8 * a * a != (4 * x2 + 1) ** 2 for a in range(-300, 301) for x2 in range(-300, 301)),
       'C1#19 exact integer check: 8 x1^2 != (4x2+1)^2 on |x|<=300 (left even, right odd), so f(x) > 0 everywhere')
    # infimum 0: best value over |x2| <= N goes to 0, roughly like 1/|4x2+1|
    recs = []
    for N in (10, 100, 1000, 10000):
        best = min(min(abs(s2 - 4 * a / (4 * x2 + 1)) for a in
                       (math.floor(s2 * (4 * x2 + 1) / 4), math.ceil(s2 * (4 * x2 + 1) / 4)))
                   for x2 in range(-N, N + 1))
        recs.append(best)
    ok(all(recs[i + 1] < recs[i] for i in range(3)) and recs[-1] < 1e-5 and
       all(abs(s2 - 4 * round(s2 * (4 * x2 + 1) / 4) / (4 * x2 + 1)) <= 2 / abs(4 * x2 + 1) + 1e-12
           for x2 in range(1, 5000)),
       f'C1#19 best f over |x2|<=10,100,1000,1e4: {", ".join(f"{r:.1e}" for r in recs)} -> 0; each x2 gives f <= 2/|4x2+1|')


def polar_finite_2d(gens):
    """Polar {b : a.b <= 0 for all a in cone(gens)} = {b : g.b <= 0 for all g}."""
    return np.array(gens, float)


def in_polar(b, gens):
    return all(np.dot(g, b) <= 1e-12 for g in gens)


def c1p23():
    # n = 1: every cone is one of {}, {0}, [0,inf), (-inf,0], R.  Represent a cone in R by
    # the set of signs it contains; polar via a.b <= 0 on the sign representatives.
    reps = {'-': -1.0, '0': 0.0, '+': 1.0}
    def polar1(S):
        return frozenset(k for k, b in reps.items() if all(reps[s] * b <= 0 for s in S))
    cones = [frozenset(), frozenset('0'), frozenset('0+'), frozenset('-0'), frozenset('-0+')]
    res = {''.join(sorted(S)) or 'empty': (polar1(polar1(S)) == S) for S in cones}
    ok(res == {'empty': False, '0': True, '+0': True, '-0': True, '+-0': True},
       f'C1#23e/f n=1: S=(S^perp)^perp for every nonempty cone in R; fails only for S=empty (empty^perp=R, R^perp={0}) {res}')
    # (d) strict inclusion, smallest case n=1, S={1}: S^perp=(-inf,0], (S^perp)^perp=[0,inf)
    ok(polar1(frozenset('+')) == frozenset('-0') and polar1(polar1(frozenset('+'))) == frozenset('0+'),
       'C1#23d n=1, S={1} (not a cone): S^perp=(-inf,0], bipolar=[0,inf) strictly contains S')
    # (a),(b) closure under scaling/addition, random check in R^2 with S finite
    rng = np.random.default_rng(23)
    S = rng.normal(size=(4, 2)); S[:, 0] = np.abs(S[:, 0]) + 0.1  # right half-plane points
    good = True
    for _ in range(2000):
        t, u = rng.normal(size=2), rng.normal(size=2)
        if in_polar(t, S) and in_polar(u, S):
            good &= in_polar(2.7 * t, S) and in_polar(t + u, S)
    ok(good, 'C1#23a,b random R^2 check: t,u in S^perp => 2.7t and t+u in S^perp')
    # (f) n=2 examples, each violating exactly one property
    # not a cone: closed unit disk D. a.b <= 0 for all |a|<=1 forces b=0 (take a=b/|b|).
    b = np.array([0.3, -0.2])
    ok(np.dot(b / np.linalg.norm(b), b) > 0, 'C1#23f disk (closed, convex, not a cone): any b!=0 fails at a=b/|b|, so D^perp={0}, bipolar=R^2 != D')
    # not convex: S = ray(e1) U ray(e2) (closed cone). S^perp = {b<=0}; bipolar = {a>=0} contains (1,1) not in S
    gens = [(1, 0), (0, 1)]
    Sperp_gens = [(-1, 0), (0, -1)]          # generators of {b <= 0}
    pts_ok = all(in_polar(np.array(p), gens) == (p[0] <= 0 and p[1] <= 0)
                 for p in itertools.product(range(-3, 4), repeat=2))
    ok(pts_ok and in_polar(np.array([1.0, 1.0]), Sperp_gens),
       'C1#23f two rays e1,e2 (closed cone, not convex): S^perp = third quadrant, bipolar = first quadrant contains (1,1) not in S')
    # not closed: S = {y>0} U {0}. b=(0,-1) in S^perp; b with b1!=0 or b2>0 is not (witness points of S)
    def in_S_perp_open(b, eps=1e-6):
        wit = [(np.sign(b[0]) if b[0] != 0 else 0.0, eps), (0.0, 1.0)]
        return all(np.dot(w, b) <= 0 for w in wit)
    grid = [np.array(p, float) for p in itertools.product(range(-3, 4), repeat=2)]
    perp = [tuple(p) for p in grid if in_S_perp_open(p)]
    ok(sorted(perp) == [(0.0, -3.0), (0.0, -2.0), (0.0, -1.0), (0.0, 0.0)] and np.dot((1, 0), (0, -1)) <= 0,
       'C1#23f open half-plane plus 0 (convex cone, not closed): S^perp = {(0,t): t<=0}, bipolar = {y>=0} contains (1,0) not in S')


def c1p27():
    sols = []
    for p in range(3, 20):
        ang = 180 - 360 / p
        for k in range(3, 20):
            if k * ang < 360 - 1e-9:
                sols.append((p, k, k * ang))
    ok([(p, k) for p, k, _ in sols] == [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3)],
       f'C1#27 (p-gon faces, k per vertex) with k*(180-360/p) < 360: {[(p, k) for p, k, _ in sols]}')
    ok(sols[0][2] == 180.0,
       'C1#27 tetrahedron angle sum is exactly 180 (3 x 60), so "strictly between 180 and 360" would wrongly exclude it')
    counts = {}
    for p, k, _ in sols:
        E = 2 * p * k // (2 * p + 2 * k - p * k)
        counts[(p, k)] = (2 * E // k, E, 2 * E // p)  # V, E, F
    ok(counts == {(3, 3): (4, 6, 4), (3, 4): (6, 12, 8), (3, 5): (12, 30, 20), (4, 3): (8, 12, 6), (5, 3): (20, 30, 12)}
       and all(counts[(p, k)][0] == counts[(k, p)][2] for p, k in counts),
       f'C1#27 (V,E,F) {counts}; (p,k)<->(k,p) swaps V and F: tetra self-dual, cube<->octa, dodeca<->icosa')
    # cuboctahedron = cube with corners cut to edge midpoints; dual = rhombic dodecahedron
    P = np.array([v for v in itertools.product((-1, 0, 1), repeat=3) if sorted(map(abs, v)) == [0, 1, 1]], float)
    def faces(pts):
        h = ConvexHull(pts)
        planes = {}
        for eq in h.equations:
            key = tuple(np.round(eq, 6))
            planes[key] = eq
        fl = []
        for eq in planes.values():
            on = [i for i in range(len(pts)) if abs(np.dot(eq[:3], pts[i]) + eq[3]) < 1e-7]
            fl.append((eq, on))
        return fl
    fc = faces(P)
    sizes = sorted(len(on) for _, on in fc)
    ok(len(P) == 12 and sizes == [3] * 8 + [4] * 6,
       'C1#27 cut cube (cuboctahedron): 12 vertices, 8 triangles + 6 squares')
    D = np.array([-eq[:3] / eq[3] for eq, _ in fc])  # polar: one vertex per face
    fd = faces(D)
    dsz = sorted(len(on) for _, on in fd)
    deg = sorted(sum(1 for _, on in fd if i in on) for i in range(len(D)))
    ok(len(D) == 14 and dsz == [4] * 12 and deg == [3] * 8 + [4] * 6,
       'C1#27 its dual: 14 vertices (8 of degree 3, 6 of degree 4), 12 quadrilateral faces = rhombic dodecahedron')


# ===================================================================== Ch. 6
def c6p8():
    # 1x1: min x s.t. -x >= 1  (x <= -1). Tableau row: x + s = -1, no negative entry.
    t = make([[-1]], [1], [1])
    st, tr = dual_simplex(t)
    ok(st == ('infeasible', 0) and tr == [], 'C6#8 1x1: row x + s = -1 has RHS<0 and no negative entry -> primal infeasible at once')
    r = lp_status([-1.0], A_ub=[[-1.0]], b_ub=[1.0], bounds=[(0, None)])  # dual: max pi, -pi <= 1, pi >= 0
    ok(r.status == 3, 'C6#8 1x1 dual  max pi s.t. -pi <= 1, pi >= 0  is unbounded along pi = t')
    # 2x2: min x1+x2 s.t. x1 - x2 >= 1, -x1 + x2 >= 1
    A, b = [[1, -1], [-1, 1]], [1, 1]
    t = make(A, b, [1, 1])
    st, tr = dual_simplex(t)
    r_inf = st[1] if isinstance(st, tuple) else None
    row = t['T'][r_inf] if r_inf is not None else None
    ok(st[0] == 'infeasible' and len(tr) == 1 and all(v >= 0 for v in row) and t['rhs'][r_inf] == -2,
       f'C6#8 2x2: one pivot, then row {[str(v) for v in row]} | {t["rhs"][r_inf]} (0 x1 + 0 x2 + s1 + s2 = -2)')
    # multipliers on the original rows: slack columns of that row = (1,1); ray of the dual
    y = np.array([float(v) for v in row[2:]])
    An, bn = np.array(A, float), np.array(b, float)
    ok(np.allclose(y, [1, 1]) and np.all(An.T @ y <= 1e-12) and bn @ y > 0,
       'C6#8 dual ray d=(1,1): A^T d = 0 <= 0, d >= 0, b.d = 2 > 0 (adding the two rows gives 0 >= 2)')
    r = lp_status(-bn, A_ub=An.T, b_ub=[1.0, 1.0], bounds=[(0, None)] * 2)
    ok(r.status == 3 and lp_status([1, 1], A_ub=-An, b_ub=-bn, bounds=[(0, None)] * 2).status == 2,
       'C6#8 linprog: primal infeasible, dual unbounded')


def c6p13():
    # find x >= 0 with A x <= b using dual simplex with c = 0 (all reduced costs 0: dual feasible)
    def run(A, b, rule='bland'):
        # A x <= b  <=>  -A x >= -b ; make() wants Ax >= b
        t = make([[-v for v in row] for row in A], [-v for v in b], [0] * len(A[0]))
        st, tr = dual_simplex(t, rule=rule)
        n = len(A[0])
        x = [F(0)] * (n + len(A))
        for i, bv in enumerate(t['basis']):
            x[bv] = t['rhs'][i]
        return st, x[:n], tr
    st, x, _ = run([[-1]], [-1])
    ok(st == 'optimal' and x == [1], 'C6#13 1x1: -x <= -1 -> one pivot, x = 1')
    st, x, _ = run([[1]], [-1])
    ok(st[0] == 'infeasible', 'C6#13 1x1: x <= -1 -> pivot row has no negative entry: infeasible')
    st, x, tr = run([[1, -1], [-1, -1]], [-1, -3])
    ok(st == 'optimal' and x == [1, 2] and len(tr) == 2,
       f'C6#13 2x2: x1 - x2 <= -1, -x1 - x2 <= -3 -> x = {[str(v) for v in x]} after 2 pivots')
    # random: dual simplex (Bland-type ties) with c = 0 agrees with linprog feasibility
    random.seed(13)
    agree, tot, maxit_hit = 0, 0, 0
    for _ in range(1500):
        m, n = random.randint(1, 3), random.randint(1, 3)
        A = [[random.randint(-3, 3) for _ in range(n)] for _ in range(m)]
        b = [random.randint(-4, 3) for _ in range(m)]
        if min(b) >= 0:
            continue
        st, x, _ = run(A, b)
        if st == 'maxit':
            maxit_hit += 1; continue
        r = lp_status(np.zeros(n), A_ub=np.array(A, float), b_ub=np.array(b, float), bounds=[(0, None)] * n)
        feas = (r.status == 0)
        mine = (st == 'optimal') and all(v >= 0 for v in x) and \
            all(sum(A[i][j] * x[j] for j in range(n)) <= b[i] for i in range(m))
        tot += 1
        agree += (mine == feas) and (st == 'optimal') == feas
    ok(tot > 800 and agree == tot and maxit_hit == 0,
       f'C6#13 random b with a negative entry: dual simplex with c=0 (smallest-index rule) finds a feasible x or proves infeasibility, matches linprog on {agree}/{tot}')


def primal_dual_15(beta, step='phase1'):
    """min x0 s.t. x0 - s_i = beta_i (s_i >= 0, x0 >= 0). Columns: x0, s_1..s_m.
    Dual: max beta.pi s.t. sum pi <= 1 (x0), -pi_i <= 0 (s_i).
    Start pi = e_1.  Returns number of dual updates and the final pi."""
    m = len(beta)
    beta = np.array(beta, float)
    A = np.hstack([np.ones((m, 1)), -np.eye(m)])
    c = np.zeros(m + 1); c[0] = 1
    pi = np.zeros(m); pi[0] = 1
    updates = 0
    uniq_all = True
    while True:
        slack = c - A.T @ pi
        I = [j for j in range(m + 1) if abs(slack[j]) < 1e-9]
        rp = lp_status(np.zeros(len(I)), A_eq=A[:, I], b_eq=beta, bounds=[(0, None)] * len(I))
        if rp.status == 0:
            return updates, pi, uniq_all
        if step == 'phase1':
            # dual of phase I:  max beta.lam  s.t. A_I^T lam <= 0, lam <= 1
            Ab = np.vstack([A[:, I].T])
            r = lp_status(-beta, A_ub=Ab, b_ub=np.zeros(len(I)), bounds=[(None, 1)] * m)
            lam, v = r.x, -r.fun
            for k in range(m):  # uniqueness of lam over the optimal face
                for sgn in (1, -1):
                    e = np.zeros(m); e[k] = sgn
                    rr = lp_status(e, A_ub=np.vstack([Ab, -beta]), b_ub=np.r_[np.zeros(len(I)), -v + 1e-9],
                                   bounds=[(None, 1)] * m)
                    uniq_all &= abs(sgn * rr.fun - lam[k]) < 1e-6
        else:  # 'jump': lam = e_m - e_1-type direction toward the largest beta
            lam = np.zeros(m); lam[-1] = 1; lam[int(np.argmax(pi))] -= 1
            assert beta @ lam > 0 and np.all(A[:, I].T @ lam <= 1e-12)
        g = A.T @ lam
        cand = [(slack[j] / g[j]) for j in range(m + 1) if j not in I and g[j] > 1e-12]
        theta = min(cand)
        pi = pi + theta * lam
        updates += 1


def c6p15():
    res = []
    good = True
    for m in range(1, 7):
        beta = sorted(random.Random(m).sample(range(1, 50), m))
        u, pi, uniq = primal_dual_15(beta)
        res.append(u)
        good &= (u == m - 1) and np.allclose(pi, np.eye(m)[-1]) and uniq
    ok(good, f'C6#15 phase-I direction (unique each time): dual updates for m=1..6 = {res} (= m-1), ends at pi = e_m')
    # intermediate pattern for m = 4: pi after each step is uniform on the not-yet-dropped indices
    beta = [2, 3, 7, 11]
    m = 4
    A = np.hstack([np.ones((m, 1)), -np.eye(m)])
    pis = []
    pi = np.array([1.0, 0, 0, 0])
    # replay with the same routine but record: simplest is to recompute theta by the formula 1/(m-k)
    expect = [np.r_[np.zeros(k), np.ones(m - k) / (m - k)] for k in range(1, m)]
    # run and capture
    def run_capture(beta):
        out = []
        b = np.array(beta, float)
        p = np.array([1.0, 0, 0, 0])
        c = np.zeros(m + 1); c[0] = 1
        while True:
            slack = c - A.T @ p
            I = [j for j in range(m + 1) if abs(slack[j]) < 1e-9]
            if lp_status(np.zeros(len(I)), A_eq=A[:, I], b_eq=b, bounds=[(0, None)] * len(I)).status == 0:
                return out
            r = lp_status(-b, A_ub=A[:, I].T, b_ub=np.zeros(len(I)), bounds=[(None, 1)] * m)
            g = A.T @ r.x
            th = min(slack[j] / g[j] for j in range(m + 1) if j not in I and g[j] > 1e-12)
            p = p + th * r.x
            out.append(p.copy())
    seq = run_capture(beta)
    ok(len(seq) == 3 and all(np.allclose(s, e) for s, e in zip(seq, expect)),
       f'C6#15 m=4: pi goes (1,0,0,0) -> (0,1/3,1/3,1/3) -> (0,0,1/2,1/2) -> (0,0,0,1)')
    res2 = [primal_dual_15(sorted(random.Random(m).sample(range(1, 50), m)), step='jump')[0] for m in range(2, 7)]
    ok(res2 == [1] * 5, 'C6#15 a valid improving direction lam = e_m - e_1 reaches pi = e_m after 1 dual update (m=2..6)')


def c6p24():
    # primal: max 3x1 + 2x2 s.t. 2x1 + x2 <= 2  (min -3x1 - 2x2; columns x1, x2, s)
    t = make_eq([[2, 1, 1]], [2], [-3, -2, 0], basis=[2])
    st, tr = primal_simplex(t)
    ok(st == 'optimal' and tr == [(0, 2), (1, 0)] and t['rhs'][0] == 2,
       f'C6#24 primal: max 3x1+2x2, 2x1+x2<=2: x1 enters, then x2 enters and x1 leaves (trace {tr}); optimum x2=2, value 4')
    # dual simplex: min 2y s.t. 2y >= 3, y >= 2  (columns y, s1, s2)
    t = make([[2], [1]], [3, 2], [2])
    st, tr = dual_simplex(t)
    ok(st == 'optimal' and tr == [(0, 1), (1, 2)] and t['rhs'][t['basis'].index(0)] == 2,
       f'C6#24 dual simplex: min 2y, 2y>=3, y>=2: s1 leaves (y enters), next s1 enters (s2 leaves); trace {tr}; y=2')
    # the two TRUE claims, random tests including degenerate data
    random.seed(24)
    bad_p = bad_d = np_ = nd = 0
    for _ in range(12000):
        m, n = random.randint(1, 3), random.randint(1, 3)
        A = [[random.randint(-2, 3) for _ in range(n)] for _ in range(m)]
        # primal: min c.x, A x <= b, b >= 0 (slack basis feasible)
        b = [random.randint(0, 3) for _ in range(m)]
        c = [random.randint(-3, 2) for _ in range(n)]
        t = make_eq([row + [int(i == k) for k in range(m)] for i, row in enumerate(A)], b, c + [0] * m,
                    basis=[n + i for i in range(m)])
        st, tr = primal_simplex(t)
        for (e1, l1), (e2, l2) in zip(tr, tr[1:]):
            np_ += 1
            bad_p += (e2 == l1)
        # dual simplex: min c.x, A x >= b with c >= 0
        b = [random.randint(-2, 4) for _ in range(m)]
        c = [random.randint(0, 3) for _ in range(n)]
        t = make(A, b, c)
        st, tr = dual_simplex(t)
        for (e1, l1), (e2, l2) in zip(tr, tr[1:]):
            nd += 1
            bad_d += (l2 == e1)
    ok(bad_p == 0 and np_ > 500,
       f'C6#24 primal: variable that just left never enters at the next pivot ({np_} consecutive pivot pairs)')
    ok(bad_d == 0 and nd > 500,
       f'C6#24 dual simplex: variable that just entered never leaves at the next pivot ({nd} consecutive pivot pairs)')


def c6p27():
    def ray_info(A, b, c):
        t = make(A, b, c)
        st, _ = dual_simplex(t)
        js = [i for i in range(len(b)) if t['rhs'][i] == 0]
        return st, t, js
    # n=1 (b): min x s.t. x >= 1, 2x >= 2 -> degenerate; dual optimal set is a segment
    st, t, js = ray_info([[1], [2]], [1, 2], [1])
    row = t['T'][js[0]]
    v, rng = dual_opt_range([[1], [2]], [1, 2], [1])
    ok(st == 'optimal' and len(js) == 1 and any(r < 0 and t['d'][k] > 0 for k, r in enumerate(row))
       and np.allclose(rng, [(0, 1), (0, 0.5)], atol=1e-7),
       f'C6#27b n=1: x>=1, 2x>=2: zero row {[str(r) for r in row]}, d={[str(x) for x in t["d"]]}; dual optima pi1+2pi2=1: segment')
    # n=1 (c): min x s.t. 3x >= 3, -x >= -1  -> zero row with no negative entry: ray
    st, t, js = ray_info([[3], [-1]], [3, -1], [1])
    row = t['T'][js[0]]
    A, b, c = np.array([[3.0], [-1.0]]), np.array([3.0, -1.0]), np.array([1.0])
    pi0 = np.array([1 / 3, 0.0])
    # direction -(B^{-1})_{j,:} = -(slack columns of row j) for this set-up (rows were multiplied by -1)
    dirn = np.array([float(v) for v in row[1:]])
    ray_ok = all(np.all(A.T @ (pi0 + s * dirn) <= c + 1e-9) and np.all(pi0 + s * dirn >= -1e-12)
                 and abs(b @ (pi0 + s * dirn) - 1) < 1e-9 for s in (0, 1, 10, 1e4))
    ok(st == 'optimal' and all(r >= 0 for r in row) and ray_ok,
       f'C6#27c n=1: 3x>=3, x<=1: zero row {[str(r) for r in row]} has no negative entry; pi=(1/3,0)+s(1/3,1) optimal for all s>=0')
    # n=2 (a): min x1 + 2x2 s.t. x1 + 2x2 >= 1, -x1 + 2x2 >= -1 -> degenerate optimum, unique dual
    A, b, c = [[1, 2], [-1, 2]], [1, -1], [1, 2]
    st, t, js = ray_info(A, b, c)
    row = t['T'][js[0]]
    v, rng = dual_opt_range(A, b, c)
    xb = {bv: t['rhs'][i] for i, bv in enumerate(t['basis'])}
    ok(st == 'optimal' and len(js) == 1 and xb.get(0) == 1 and
       all(abs(lo - hi) < 1e-7 for lo, hi in rng) and np.allclose([r[0] for r in rng], [1, 0]) and
       all(t['d'][k] == 0 for k, r in enumerate(row) if r < 0),
       f'C6#27a n=2: x*=(1,0), slack s2 basic at 0, row {[str(r) for r in row]}; its negative entry sits on d=0 column; dual unique pi=(1,0)')


if __name__ == '__main__':
    for f in (c1p13, c1p16, c1p19, c1p23, c1p27, c6p8, c6p13, c6p15, c6p24, c6p27):
        f()
    print(f'FAILURES: {ok.fails}')
