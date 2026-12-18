"""Verification for batch 1 ladder cards (Ch. 2 #1, 20, 24, 27, 29, 30, 34; Ch. 3 #10, 29).
Run: python3 -I b01_checks.py   (needs numpy, scipy)"""
import itertools
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond: ok.fails += 1
ok.fails = 0

def lp(c, A_ub=None, b_ub=None, A_eq=None, b_eq=None, bounds=None):
    """Return ('opt', value) | ('infeasible', None) | ('unbounded', None)."""
    n = len(c)
    if bounds is None: bounds = [(0, None)] * n
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    if r.status == 0: return ('opt', r.fun)
    if r.status == 2: return ('infeasible', None)
    if r.status == 3: return ('unbounded', None)
    raise RuntimeError(r.message)

# ---------- Ch. 2 #1 ----------
def p2_1():
    # g(x) = x, x* = -1: g(x*) < 0.  binding <=> g = 0; slack <=> g > 0 (Def. 2.2).
    g = -1.0
    binding, slack = (g == 0), (g > 0)
    ok((not binding) and (not slack), "2.1: g(x)=x at x*=-1 is neither binding nor slack (violated)")
    # for feasible points (g >= 0) the two statements agree
    agree = all(((v == 0) == (not v > 0)) for v in [0.0, 0.5, 2.0])
    ok(agree, "2.1: on feasible points (g>=0) 'binding' and 'not slack' coincide")

# ---------- Ch. 2 #20 ----------
def p2_20():
    vals = [-2, -1, 0, 1, 2]
    bad, both, pf_df_count = 0, 0, {}
    for a, b, c in itertools.product(vals, repeat=3):
        P = lp([c], A_ub=[[-a]], b_ub=[-b])                    # min cx, ax >= b, x >= 0
        D = lp([-b], A_ub=[[a]], b_ub=[c])                     # max b pi, a pi <= c, pi >= 0
        Dst = D[0]
        key = (P[0], Dst)
        pf_df_count[key] = pf_df_count.get(key, 0) + 1
        if P[0] == 'opt' and Dst == 'opt':
            both += 1
            if abs(P[1] - (-D[1])) > 1e-9: bad += 1
        if P[0] != 'infeasible' and Dst != 'infeasible' and (P[0] != 'opt' or Dst != 'opt'):
            bad += 1   # both feasible must imply both optimal
    ok(bad == 0, f"2.20: all 125 sign/value cases a,b,c in -2..2: both feasible => equal optima ({both} such cases)")
    ok(pf_df_count.get(('infeasible', 'infeasible'), 0) > 0,
       "2.20: both-infeasible occurs in the 1x1 case (needs a=0, b>0, c<0)")
    # closed-form answer key
    def formula(a, b, c):
        if a > 0: return None if c < 0 else c * max(b, 0) / a
        if a < 0:
            if b > 0: return 'inf'
            return 0 if c >= 0 else c * b / a
        if b > 0: return 'inf'
        return None if c < 0 else 0
    mism = 0
    for a, b, c in itertools.product(vals, repeat=3):
        P = lp([c], A_ub=[[-a]], b_ub=[-b]); f = formula(a, b, c)
        if f == 'inf': mism += P[0] != 'infeasible'
        elif f is None: mism += P[0] != 'unbounded'
        else: mism += not (P[0] == 'opt' and abs(P[1] - f) < 1e-9)
    ok(mism == 0, "2.20: case formula (split on sign of a, then b, c) matches LP on all 125 cases")

# ---------- Ch. 2 #24 ----------
def p2_24():
    # 1x1: min x s.t. -x = -1, x >= 0. Primal opt 1. Dual max b*pi s.t. a*pi <= c, pi free.
    P = lp([1], A_eq=[[-1]], b_eq=[-1])
    Dfree = lp([1], A_ub=[[-1]], b_ub=[1], bounds=[(None, None)])   # max -pi -> min pi
    Dpos = lp([1], A_ub=[[-1]], b_ub=[1], bounds=[(0, None)])
    ok(P == ('opt', 1.0) and abs(-Dfree[1] - 1) < 1e-9, "2.24: a=b=-1,c=1: primal 1, free-sign dual 1 at pi=-1")
    ok(abs(-Dpos[1] - 0) < 1e-9, "2.24: same LP with dual restricted to pi>=0 gives only 0 < 1 (sign must be free)")
    # random weak duality checks with free pi
    rng = np.random.default_rng(24); viol = 0; eqs = 0; cs_bad = 0
    for _ in range(300):
        m, n = rng.integers(1, 4), rng.integers(1, 5)
        A = rng.integers(-3, 4, (m, n)).astype(float); x = rng.integers(0, 4, n).astype(float)
        b = A @ x; pi = rng.integers(-3, 4, m).astype(float)
        c = A.T @ pi + rng.integers(0, 3, n)                         # pi dual feasible
        if c @ x < b @ pi - 1e-9: viol += 1
        gap = c @ x - b @ pi; cs = x @ (c - A.T @ pi)
        if abs(gap - cs) > 1e-9: cs_bad += 1                         # gap = x.(c - A^T pi) exactly
    ok(viol == 0 and cs_bad == 0, "2.24: 300 random pairs: c.x >= b.pi and gap = x.(c - A^T pi) (only column CS terms)")

# ---------- Ch. 2 #27 ----------
def p2_27():
    # (a) P = {x1 <= 1, x >= 0} in R^2 (unbounded in x2), c = (1, 0)
    A, b, c = [[1, 0]], [1], np.array([1., 0.])
    mn, mx = lp(c, A, b), lp(-c, A, b)
    ok(mn[0] == 'opt' and mx[0] == 'opt' and abs(mn[1]) < 1e-9 and abs(-mx[1] - 1) < 1e-9,
       "2.27a: P={x1<=1, x>=0} unbounded, c=(1,0): min 0 and max 1 both optimal")
    # (b) P = nonnegative quadrant (0x <= 1), c = (1,-1): both unbounded
    A, b, c = [[0, 0]], [1], np.array([1., -1.])
    ok(lp(c, A, b)[0] == 'unbounded' and lp(-c, A, b)[0] == 'unbounded',
       "2.27b: n=2, P=quadrant, c=(1,-1): min and max both unbounded")
    # n=1: never both unbounded (enumerate small data with P unbounded)
    both = 0; cases = 0
    for m in (1, 2):
        for Arow in itertools.product([-2, -1, 0, 1, 2], repeat=m):
            for brow in itertools.product([-1, 0, 1], repeat=m):
                A = [[a] for a in Arow]
                if lp([-1], A, list(brow))[0] != 'unbounded': continue   # need P unbounded (max x unbounded)
                for cc in [-2, -1, 1, 2]:
                    cases += 1
                    both += lp([cc], A, list(brow))[0] == 'unbounded' and lp([-cc], A, list(brow))[0] == 'unbounded'
    ok(cases > 0 and both == 0, f"2.27b: n=1, m<=2, small data, P unbounded ({cases} cases): never both unbounded")

# ---------- Ch. 2 #29 ----------
def status_pair(A, b, c):
    A = np.asarray(A, float); m, n = A.shape
    P = lp(c, A_ub=-A, b_ub=-np.asarray(b, float))
    D = lp(-np.asarray(b, float), A_ub=A.T, b_ub=c)
    return P[0], D[0]
def p2_29():
    # 1x1 both infeasible only with a = 0
    found_nonzero = False; found_zero = False
    for a, b, c in itertools.product([-2, -1, 0, 1, 2], repeat=3):
        if status_pair([[a]], [b], [c]) == ('infeasible', 'infeasible'):
            if a == 0: found_zero = True
            else: found_nonzero = True
    ok(found_zero and not found_nonzero, "2.29: 1x1: both infeasible occurs, but only with a=0 (e.g. 0x>=1, min -x)")
    # 1x2 and 2x1 with all-nonzero A: never both infeasible
    nz = [-2, -1, 1, 2]; v = [-1, 0, 1]; hit = 0
    for A in itertools.product(nz, repeat=2):
        for b in itertools.product(v, repeat=1):
            for c in itertools.product(v, repeat=2):
                hit += status_pair([list(A)], list(b), list(c)) == ('infeasible', 'infeasible')
        for b in itertools.product(v, repeat=2):
            for c in itertools.product(v, repeat=1):
                hit += status_pair([[A[0]], [A[1]]], list(b), list(c)) == ('infeasible', 'infeasible')
    ok(hit == 0, "2.29: 1x2 and 2x1 with all entries nonzero: never both infeasible")
    ok(status_pair([[1, -1], [-1, 1]], [1, 1], [-1, -1]) == ('infeasible', 'infeasible'),
       "2.29: 2x2 example min -x1-x2, x1-x2>=1, -x1+x2>=1: primal and dual infeasible")

# ---------- Ch. 2 #30 ----------
def alg_free(A, b, c, tol=1e-9):
    A = np.asarray(A, float); b = np.asarray(b, float); c = np.asarray(c, float)
    x, *_ = np.linalg.lstsq(A, b, rcond=None)
    if np.linalg.norm(A @ x - b) > 1e-7: return ('infeasible', None)
    y, *_ = np.linalg.lstsq(A.T, c, rcond=None)
    if np.linalg.norm(A.T @ y - c) > 1e-7: return ('unbounded', None)
    return ('opt', float(c @ x))
def p2_30():
    rng = np.random.default_rng(30); mism = 0; kinds = set()
    for _ in range(400):
        m, n = rng.integers(1, 4), rng.integers(1, 4)
        A = rng.integers(-2, 3, (m, n)).astype(float)
        if rng.random() < 0.3: A[-1] = A[0] * rng.integers(-2, 3)        # rank deficiency
        b = rng.integers(-2, 3, m).astype(float)
        c = A.T @ rng.integers(-2, 3, m) if rng.random() < 0.5 else rng.integers(-2, 3, n).astype(float)
        mine = alg_free(A, b, c); ref = lp(c, A_eq=A, b_eq=b, bounds=[(None, None)] * n)
        kinds.add(mine[0])
        if mine[0] != ref[0] or (mine[0] == 'opt' and abs(mine[1] - ref[1]) > 1e-6): mism += 1
    ok(mism == 0 and kinds == {'opt', 'unbounded', 'infeasible'},
       "2.30: algorithm (solve Ax=b; optimal iff c in row space of A, else unbounded) matches LP on 400 instances, all 3 outcomes seen")
    # n=2, m=1: c not perpendicular to the line -> unbounded; perpendicular -> constant
    ok(alg_free([[1, 1]], [1], [1, 0])[0] == 'unbounded' and alg_free([[1, 1]], [1], [2, 2])[0] == 'opt' and abs(alg_free([[1, 1]], [1], [2, 2])[1] - 2) < 1e-9,
       "2.30: n=2,m=1 line x1+x2=1: c=(1,0) unbounded; c=(2,2) every point optimal, value 2")

# ---------- Ch. 2 #34 ----------
def hull_degenerate(pts):
    """True if some hull vertex lies on more than d facets (coplanar triangles merged into one facet)."""
    d = pts.shape[1]; h = ConvexHull(pts)
    eq = h.equations / np.linalg.norm(h.equations[:, :-1], axis=1, keepdims=True)
    _, plane_id = np.unique(np.round(eq, 6), axis=0, return_inverse=True)
    plane_id = np.ravel(plane_id)
    for v in h.vertices:
        facets = {plane_id[k] for k, simp in enumerate(h.simplices) if v in simp}
        if len(facets) > d: return True, len(h.vertices)
    return False, len(h.vertices)
def p2_34():
    rng = np.random.default_rng(34)
    # (a) random Ax<=b, Gaussian: no basic solution with > n binding
    deg = 0
    for n, m in [(2, 5), (3, 6)]:
        for _ in range(200):
            A = rng.normal(1, 1, (m, n)); b = rng.normal(1, 1, m)
            for S in itertools.combinations(range(m), n):
                B = A[list(S)]
                if abs(np.linalg.det(B)) < 1e-12: continue
                x = np.linalg.solve(B, b[list(S)])
                if np.sum(np.abs(A @ x - b) < 1e-9) > n: deg += 1
    ok(deg == 0, "2.34a: 400 Gaussian systems (n=2,3): no basic solution has more than n binding constraints")
    # (b) 2D: polygon hull never degenerate; 3D with 4 points never; 3D with 5 points: positive fraction
    d2 = sum(hull_degenerate(rng.normal(0, 1, (k, 2)))[0] for k in (4, 6, 10) for _ in range(200))
    ok(d2 == 0, "2.34b: 600 Gaussian point sets in R^2: hull never degenerate")
    d34 = sum(hull_degenerate(rng.normal(0, 1, (4, 3)))[0] for _ in range(300))
    ok(d34 == 0, "2.34b: 300 sets of 4 Gaussian points in R^3 (tetrahedron): never degenerate")
    res = [hull_degenerate(rng.normal(0, 1, (5, 3))) for _ in range(2000)]
    frac = np.mean([r[0] for r in res])
    iff = all(r[0] == (r[1] >= 5) for r in res)
    ok(0.2 < frac < 1 and iff, f"2.34b: 5 Gaussian points in R^3: degenerate in {frac:.2f} of trials, exactly when hull has 5 vertices")
    # (c) uniform in unit cube: P(degenerate) increases toward 1
    est = {}
    for k in (5, 8, 20, 100):
        r = [hull_degenerate(rng.random((k, 3))) for _ in range(400)]
        est[k] = np.mean([x[0] for x in r])
        if not all(x[0] == (x[1] >= 5) for x in r): est[k] = -1
    ok(min(est.values()) >= 0 and est[5] < est[20] <= est[100] and est[100] == 1.0,
       f"2.34c: uniform cube, P(degenerate) estimates {est} rise to 1; degenerate iff >=5 hull vertices")

# ---------- Ch. 3 #10 ----------
def saddles(M):
    M = np.asarray(M); return [(i, j) for i in range(M.shape[0]) for j in range(M.shape[1])
                               if M[i, j] == M[i].min() and M[i, j] == M[:, j].max()]
def p3_10():
    ok(len(saddles([[0, 0]])) == 2, "3.10: 1x2 matrix [0 0] has two saddlepoints (statement false with ties)")
    many = 0; distinct_many = 0; value_differs = 0
    for shape in [(1, 2), (2, 1), (2, 2), (2, 3), (3, 3)]:
        for e in itertools.product(range(3), repeat=shape[0] * shape[1]):
            M = np.array(e).reshape(shape); S = saddles(M)
            if len(S) > 1:
                many += 1
                if len(set(e)) == len(e): distinct_many += 1
                if len({M[s] for s in S}) > 1: value_differs += 1
    ok(many > 0 and distinct_many == 0, "3.10: all matrices up to 3x3, entries 0..2: >1 saddlepoint occurs, but never with distinct entries")
    ok(value_differs == 0, "3.10: whenever several saddlepoints exist, they all have the same value")
    # strict saddlepoints: at most one
    strict_many = 0
    for e in itertools.product(range(3), repeat=9):
        M = np.array(e).reshape(3, 3)
        S = [(i, j) for i in range(3) for j in range(3)
             if all(M[i, j] < M[i, k] for k in range(3) if k != j) and all(M[i, j] > M[k, j] for k in range(3) if k != i)]
        strict_many += len(S) > 1
    ok(strict_many == 0, "3.10: all 3x3 matrices, entries 0..2: never more than one strict saddlepoint")

# ---------- Ch. 3 #29 ----------
def max_support_brute(A):
    A = np.asarray(A, float); m, n = A.shape; best = 0
    for k in range(n, 0, -1):
        for S in itertools.combinations(range(n), k):
            bnds = [(1, None) if i in S else (0, 0) for i in range(n)]   # x_i >= 1 on S (cone: scale)
            if lp(np.zeros(n), A_eq=A, b_eq=np.zeros(m), bounds=bnds)[0] == 'opt': return k
    return 0
def support_lp(A, cap=True):
    A = np.asarray(A, float); m, n = A.shape
    # vars (x, y): max sum y, Ax = 0, y <= x, 0 <= y <= 1, x >= 0
    c = np.r_[np.zeros(n), -np.ones(n)]
    Aeq = np.c_[A, np.zeros((m, n))]
    Aub = np.c_[-np.eye(n), np.eye(n)]
    bnds = [(0, None)] * n + ([(0, 1)] * n if cap else [(0, None)] * n)
    r = lp(c, A_ub=Aub, b_ub=np.zeros(n), A_eq=Aeq, b_eq=np.zeros(m), bounds=bnds)
    return r
def p3_29():
    named = {'(1)': [[1]], '(1,-1)': [[1, -1]], '(1,1)': [[1, 1]], '(1,1,-1)': [[1, 1, -1]],
             '(1,1,-1,-1)': [[1, 1, -1, -1]], '[[1,-1,0],[0,1,1]]': [[1, -1, 0], [0, 1, 1]]}
    expect = {'(1)': 0, '(1,-1)': 2, '(1,1)': 0, '(1,1,-1)': 3, '(1,1,-1,-1)': 4, '[[1,-1,0],[0,1,1]]': 0}
    good = all(max_support_brute(A) == expect[k] and abs(-support_lp(A)[1] - expect[k]) < 1e-7 for k, A in named.items())
    ok(good, f"3.29: tiny instances, brute force = LP value: {expect}")
    rng = np.random.default_rng(29); mism = 0
    for _ in range(150):
        m, n = rng.integers(1, 3), rng.integers(1, 5)
        A = rng.integers(-2, 3, (m, n))
        if abs(-support_lp(A)[1] - max_support_brute(A)) > 1e-7: mism += 1
    ok(mism == 0, "3.29: 150 random A (m<=2, n<=4): LP optimum = brute-force max support")
    ok(support_lp([[1, -1]], cap=False)[0] == 'unbounded', "3.29: without y_i <= 1 the LP is unbounded (P is a cone)")
    # extreme rays of x1+x2-x3-x4=0, x>=0 have support 2, but the max support is 4
    rays_support = []
    for S in itertools.combinations(range(4), 2):
        a = np.array([1, 1, -1, -1])[list(S)]
        if a[0] * a[1] < 0: rays_support.append(2)
    ok(max(rays_support) == 2 and max_support_brute([[1, 1, -1, -1]]) == 4,
       "3.29: (1,1,-1,-1): every extreme ray has 2 positive entries, max support is 4 (sum of rays)")

if __name__ == '__main__':
    for f in [p2_1, p2_20, p2_24, p2_27, p2_29, p2_30, p2_34, p3_10, p3_29]:
        f()
    print(f"FAILURES: {ok.fails}")
