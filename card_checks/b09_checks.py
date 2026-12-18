"""Batch 9 checks: Ch10 #3,#4,#5,#9,#15; Ch15 #19,#34,#38,#39; Ch16 #10,#14,#15."""
import itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

FAIL = 0
def check(name, cond, info=None):
    global FAIL
    print(("PASS " if cond else "FAIL ") + name + (" -- " + str(info) if info is not None and str(info) != "" else ""))
    if not cond:
        FAIL += 1

def affrank(P):
    P = np.array(P, float)
    if len(P) <= 1:
        return 0
    return np.linalg.matrix_rank(P[1:] - P[0], tol=1e-9)

def facet_test(points, a, b, dim):
    """valid a.x<=b on points, and tight points span a (dim-1)-flat."""
    P = np.array(points, float)
    v = P @ a
    valid = np.all(v <= b + 1e-9)
    tight = P[np.abs(v - b) < 1e-9]
    return valid, affrank(tight) == dim - 1, len(tight), affrank(tight)

# ---------------- Chapter 10 ----------------
def km_sequence(n):
    S = [[0], [1]]
    for k in range(2, n + 1):
        S = [s + [0] for s in S] + [s + [1] for s in reversed(S)]
    return [tuple(s) for s in S]

def km_point(bits, eps):
    x = []
    for i, b in enumerate(bits):
        prev = x[-1] if i else None
        if i == 0:
            x.append(float(b))
        else:
            x.append(eps * prev if b == 0 else 1 - eps * prev)
    return np.array(x)

def km_constraints(n, eps):
    A, b = [], []
    def row(d):
        r = np.zeros(n); [r.__setitem__(k, v) for k, v in d.items()]; return r
    A.append(row({0: -1})); b.append(0)
    A.append(row({0: 1})); b.append(1)
    for i in range(1, n):
        A.append(row({i - 1: eps, i: -1})); b.append(0)   # -eps x_{i-1} + x_i >= 0
        A.append(row({i - 1: eps, i: 1})); b.append(1)    # eps x_{i-1} + x_i <= 1
    return np.array(A), np.array(b, float)

def is_edge(P, i, j):
    """segment P[i]P[j] is an edge of conv(P) iff midpoint uses no other point."""
    m = len(P); others = [k for k in range(m) if k not in (i, j)]
    mid = (P[i] + P[j]) / 2
    c = np.zeros(m); c[others] = -1
    Aeq = np.vstack([np.array(P).T, np.ones(m)]); beq = np.append(mid, 1)
    r = linprog(c, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * m, method="highs")
    return -r.fun < 1e-9

def p10_3():
    M = np.array([[.5, .5], [0, .5]]); A = M.T @ M
    check("10#3 A=[[1/4,1/4],[1/4,1/2]]", np.allclose(A, [[.25, .25], [.25, .5]]))
    area = np.pi / np.sqrt(np.linalg.det(A))
    check("10#3 area = 4*pi = pi/|det M|", np.isclose(area, 4 * np.pi) and np.isclose(area, np.pi / abs(np.linalg.det(M))))
    ev = np.linalg.eigvalsh(A)
    check("10#3 semi-axes 1/sqrt(eig) product = 4", np.isclose(np.prod(1 / np.sqrt(ev)), 4), 1 / np.sqrt(ev))
    # Monte Carlo sanity of the area
    rng = np.random.default_rng(0); X = rng.uniform(-5, 5, (400000, 2))
    est = 100 * np.mean(np.einsum('ij,jk,ik->i', X, A, X) <= 1)
    check("10#3 Monte Carlo area ~ 12.57", abs(est - 4 * np.pi) < 0.15, round(est, 3))
    M2 = np.diag([.5, 1 / 3])
    check("10#3 (ex.2 for contrast) area 6*pi", np.isclose(np.pi / abs(np.linalg.det(M2)), 6 * np.pi))

def dantzig_max(c, A, b):
    """tableau simplex, max c x, Ax<=b, x>=0, b>=0, start at slack basis; return iterations, x."""
    m, n = A.shape
    T = np.zeros((m + 1, n + m + 1)); T[:m, :n] = A; T[:m, n:n + m] = np.eye(m); T[:m, -1] = b
    T[m, :n] = -np.array(c, float)
    basis = list(range(n, n + m)); it = 0
    while True:
        j = int(np.argmin(T[m, :-1]))
        if T[m, j] >= -1e-12:
            break
        ratios = [T[i, -1] / T[i, j] if T[i, j] > 1e-12 else np.inf for i in range(m)]
        i = int(np.argmin(ratios))
        T[i] /= T[i, j]
        for k in range(m + 1):
            if k != i:
                T[k] -= T[k, j] * T[i]
        basis[i] = j; it += 1
    x = np.zeros(n + m)
    for i, bi in enumerate(basis):
        x[bi] = T[i, -1]
    return it, x[:n], T[m, -1]

def p10_4():
    it, x, z = dantzig_max([15, 10], np.array([[1., 1.]]), np.array([300.]))
    check("10#4a original: 1 iteration to (300,0), z=4500", it == 1 and np.allclose(x, [300, 0]) and np.isclose(z, 4500), (it, x, z))
    # x1 = u/100
    it, x, z = dantzig_max([0.15, 10], np.array([[0.01, 1.]]), np.array([300.]))
    check("10#4b rescale x1=u/100: 2 iterations, u=30000 (x1=300), z=4500", it == 2 and np.allclose(x, [30000, 0]) and np.isclose(z, 4500), (it, x, z))
    # first entering is x2: reduced costs 0.15 vs 10
    it1, x1, z1 = None, None, None
    check("10#4b threshold: scaling x1=u/k gives 2 iterations iff 15/k < 10 (k=1.4 -> 1 it, k=2 -> 2 it)",
          dantzig_max([15 / 1.4, 10], np.array([[1 / 1.4, 1.]]), np.array([300.]))[0] == 1 and
          dantzig_max([15 / 2, 10], np.array([[1 / 2, 1.]]), np.array([300.]))[0] == 2)

def p10_5():
    rng = np.random.default_rng(1)
    ok = True
    for n in (1, 2, 3):
        for _ in range(200):
            M = rng.normal(size=(n, n)); A = M.T @ M
            ok &= np.allclose(A, A.T) and np.linalg.eigvalsh(A).min() > 0
    check("10#5 random nonsingular M (n=1,2,3): M^T M symmetric pd", ok)
    M = np.array([[1., 2.], [2., 4.]]); A = M.T @ M; x = np.array([2., -1.])
    check("10#5 singular M=[[1,2],[2,4]]: x=(2,-1) gives x^T A x = 0 (psd, not pd)", np.isclose(x @ A @ x, 0))
    check("10#5 n=1: M=[m], A=[m^2] > 0 iff m != 0", all((m * m > 0) == (m != 0) for m in (-2, 0, 3)))

def km_expected_random(n):
    S = km_sequence(n); rank = {v: k for k, v in enumerate(S)}
    E = {}
    for v in reversed(S):
        nb = [tuple(v[:i] + (1 - v[i],) + v[i + 1:]) for i in range(n)]
        up = [u for u in nb if rank[u] > rank[v]]
        E[v] = F(0) if not up else 1 + sum(E[u] for u in up) / len(up)
    return E[S[0]]

def p10_9():
    eps = 0.1
    for n in (2, 3):
        S = km_sequence(n); P = [km_point(s, eps) for s in S]
        A, b = km_constraints(n, eps)
        feas = all(np.all(A @ p <= b + 1e-12) for p in P)
        obj_inc = all(P[k + 1][-1] > P[k][-1] for k in range(len(P) - 1))
        check(f"10#9 n={n}: S_n points feasible and x_n strictly increasing along S_n", feas and obj_inc)
        # vertices = these 2^n points (each has n tight, lin. indep. constraints)
        okv = all(np.linalg.matrix_rank(A[np.abs(A @ p - b) < 1e-9]) == n for p in P)
        check(f"10#9 n={n}: each is a vertex", okv)
        adj_ok = all(is_edge(np.array(P), i, j) == (sum(a != c for a, c in zip(S[i], S[j])) == 1)
                     for i in range(len(P)) for j in range(i + 1, len(P)))
        check(f"10#9 n={n}: edges = pairs differing in one bit (cube graph)", adj_ok)
    vals = {n: km_expected_random(n) for n in range(1, 9)}
    check("10#9 exact E[iterations] n=1,2,3,4 = 1, 2, 37/12, 1387/324", vals[1] == 1 and vals[2] == 2 and vals[3] == F(37, 12) and vals[4] == F(1387, 324), {n: str(v) for n, v in vals.items() if n <= 4})
    check("10#9 E[iter] <= n^2 for n<=8 (and << 2^n-1)", all(vals[n] <= n * n for n in vals), {n: float(v) for n, v in vals.items()})

def p10_15():
    for n in (2, 3, 4):
        S = km_sequence(n); N = 2 ** n
        Y = np.array([np.array(s, float) + (j + 1) / N * np.eye(n)[-1] for j, s in enumerate(S)])
        H = ConvexHull(Y)
        allv = len(H.vertices) == N
        if n == 2:
            check("10#15 n=2: all 4 points vertices, hull is a quadrilateral (works)", allv and
                  all(is_edge(Y, i, (i + 1) % 4) for i in range(4)))
            continue
        nonadj = [(j + 1, j + 2) for j in range(N - 1) if not is_edge(Y, j, j + 1)]
        extra = [(i + 1, j + 1) for i in range(N) for j in range(i + 1, N)
                 if is_edge(Y, i, j) and sum(a != c for a, c in zip(S[i], S[j])) != 1]
        check(f"10#15 n={n}: all points are vertices", allv)
        check(f"10#15 n={n}: hull is NOT a combinatorial cube (extra edges between non-neighbours)", len(extra) > 0, f"extra edges (1-based) {extra[:6]}..., consecutive non-adjacent {nonadj}")
        e1 = [j + 1 for j in range(1, N) if is_edge(Y, 0, j)]
        check(f"10#15 n={n}: start y_1 adjacent to optimum y_{N}? {N in e1}", True, f"neighbours of y1: {e1}")
    # n=3 facets of hull: count distinct
    S = km_sequence(3); Y = np.array([np.array(s, float) + (j + 1) / 8 * np.eye(3)[-1] for j, s in enumerate(S)])
    H = ConvexHull(Y); eq = {tuple(np.round(e, 6)) for e in H.equations}
    check("10#15 n=3: hull has more than 6 facets (cube has 6)", len(eq) > 6, len(eq))

# ---------------- Chapter 15 ----------------
def hull_facets(points):
    P = np.array(points, float); H = ConvexHull(P)
    eqs = []
    for e in H.equations:
        a, b0 = e[:-1], -e[-1]
        a = a / np.max(np.abs(a)); b0 = b0 / np.max(np.abs(e[:-1]))
        key = tuple(np.round(np.append(a, b0), 6))
        if key not in eqs:
            eqs.append(key)
    return eqs

def p15_19():
    pts = [x for x in itertools.product((0, 1), repeat=3) if 9 * x[0] + 16 * x[1] + 5 * x[2] <= 20]
    check("15#19 feasible binaries = 000,100,010,001,101", sorted(pts) == sorted([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1)]), pts)
    check("15#19 10x1+16x2+5x3<=18 valid on all feasible binaries", all(10*a+16*b+5*c <= 18 for a,b,c in pts))
    # LP relaxation strictly tighter: point satisfying old but not new
    p = (1, 11 / 16, 0)
    check("15#19 (1,11/16,0) satisfies old (=20) but violates new (=21)", 9+16*p[1] <= 20 and 10+16*p[1] > 18)
    # convex hull description
    # check hull = {x in [0,1]^3: x1+x2<=1, x2+x3<=1} by vertex enumeration
    cand = []
    A = [(-1,0,0,0),(0,-1,0,0),(0,0,-1,0),(1,1,0,1),(0,1,1,1)]
    for rows in itertools.combinations(A, 3):
        M = np.array([r[:3] for r in rows], float); r = np.array([r[3] for r in rows], float)
        if abs(np.linalg.det(M)) > 1e-9:
            x = np.linalg.solve(M, r)
            if all(np.dot(a[:3], x) <= a[3] + 1e-9 for a in A):
                cand.append(tuple(np.round(x, 9)))
    check("15#19 polytope {x>=0, x1+x2<=1, x2+x3<=1} has exactly the 5 feasible points as vertices",
          sorted(set(cand)) == sorted(tuple(map(float, q)) for q in pts))
    # each of those is a facet (3 aff. indep tight points); x2<=1 is not
    names = ["x1>=0","x2>=0","x3>=0","x1+x2<=1","x2+x3<=1"]
    res = [facet_test(pts, np.array(a[:3], float), a[3], 3)[1] for a in A]
    check("15#19 all 5 inequalities are facets of the hull", all(res), dict(zip(names, res)))
    check("15#19 x1<=1 is valid but not a facet", facet_test(pts, np.array([1,0,0.]), 1, 3)[:2] == (True, False))
    check("15#19 x2<=1 is not a facet (only 1 tight point)", facet_test(pts, np.array([0,1,0.]), 1, 3)[2] == 1)
    check("15#19 10x1+16x2+5x3<=18 is not a facet", not facet_test(pts, np.array([10,16,5.]), 18, 3)[1], facet_test(pts, np.array([10,16,5.]), 18, 3))

def p15_34():
    pts = [x + (int(0 < sum(x) < 3),) for x in itertools.product((0, 1), repeat=3)]
    fac = hull_facets(pts)
    check("15#34 conv of the 8 feasible (x,y) is 4-dimensional", affrank(pts) == 4)
    print("     hull facets (a1,a2,a3,ay | rhs), a.x<=rhs:", fac)
    tests = {"y<=x1+x2+x3": (np.array([-1,-1,-1,1.]), 0), "y<=3-x1-x2-x3": (np.array([1,1,1,1.]), 3)}
    for i, j in itertools.permutations(range(3), 2):
        a = np.zeros(4); a[i] = 1; a[j] = -1; a[3] = -1
        tests[f"y>=x{i+1}-x{j+1}"] = (a, 0)
    tests["y>=0"] = (np.array([0,0,0,-1.]), 0); tests["y<=1"] = (np.array([0,0,0,1.]), 1)
    tests["x1>=0"] = (np.array([-1,0,0,0.]), 0); tests["x1<=1"] = (np.array([1,0,0,0.]), 1)
    r = {k: facet_test(pts, a, b, 4)[:2] for k, (a, b) in tests.items()}
    print("     (valid, facet):", r)
    check("15#34 y<=sum x and y<=3-sum x are facets", r["y<=x1+x2+x3"] == (True, True) and r["y<=3-x1-x2-x3"] == (True, True))
    check("15#34 all six y>=xi-xj are facets", all(r[k] == (True, True) for k in r if k.startswith("y>=x")))
    check("15#34 y>=0 valid but NOT a facet; y<=1, x1>=0, x1<=1 ARE facets", r["y>=0"] == (True, False) and all(r[k] == (True, True) for k in ["y<=1","x1>=0","x1<=1"]))
    check("15#34 hull has exactly 15 facets (8 above + y<=1 + 0<=xi<=1)", len(fac) == 15, len(fac))
    # the 8 facets alone (no bounds) with integrality give exactly the feasible set
    sols = [p for p in itertools.product((0, 1), repeat=4)
            if all(np.dot(a, p) <= b + 1e-9 for a, b in [tests[k] for k in tests if k.startswith("y>=x") or k.startswith("y<=x") or k.startswith("y<=3")])]
    check("15#34 those 8 constraints + binary => exactly the 8 feasible points", sorted(sols) == sorted(pts))

def tours(n):
    E = list(itertools.combinations(range(n), 2)); idx = {e: k for k, e in enumerate(E)}
    T = set()
    for perm in itertools.permutations(range(1, n)):
        cyc = (0,) + perm; v = [0] * len(E)
        for a, b in zip(cyc, cyc[1:] + (0,)):
            v[idx[tuple(sorted((a, b)))]] = 1
        T.add(tuple(v))
    return E, idx, sorted(T)

def p15_38():
    for n in (3, 4, 5, 6):
        E, idx, T = tours(n)
        pts = set()
        for t in T:
            ones = [k for k in range(len(E)) if t[k]]
            for r in range(len(ones) + 1):
                for sub in itertools.combinations(ones, r):
                    v = [0] * len(E); [v.__setitem__(k, 1) for k in sub]; pts.add(tuple(v))
        a = np.zeros(len(E)); a[idx[(0, 1)]] = a[idx[(0, 2)]] = a[idx[(1, 2)]] = 1
        val = max(np.dot(a, t) for t in T)  # max over U = max over tours (a>=0)
        if n == 3:
            check("15#38 n=3: u12+u13+u23<=2 is INVALID (the only tour uses all 3 edges)", val == 3)
            continue
        valid, facet, nt, rk = facet_test(list(pts), a, 2, len(E))
        check(f"15#38 n={n}: U full-dim, constraint valid and facet", affrank(list(pts)) == len(E) and val == 2 and valid and facet, f"dim={len(E)}, tight pts={nt}, aff rank={rk}")

def matchings(n):
    E = list(itertools.combinations(range(n), 2)); out = []
    for r in range(n // 2 + 1):
        for S in itertools.combinations(E, r):
            if len({v for e in S for v in e}) == 2 * r:
                out.append(tuple(int(e in S) for e in E))
    return E, out

def p15_39():
    for n in (3, 4, 5, 6):
        E, Mt = matchings(n); d = len(E); idx = {e: k for k, e in enumerate(E)}
        check(f"15#39 n={n}: matching polytope full-dim ({d})", affrank(Mt) == d)
        a = np.zeros(d); a[idx[(0, 1)]] = a[idx[(0, 2)]] = 1
        v, f, nt, rk = facet_test(Mt, a, 1, d)
        check(f"15#39(f) n={n}: x12+x13<=1 valid, NOT facet", v and not f, f"tight={nt}, rank={rk} < {d-1}")
        a = np.zeros(d); a[idx[(0, 1)]] = a[idx[(0, 2)]] = a[idx[(1, 2)]] = 1
        v, f, nt, rk = facet_test(Mt, a, 1, d)
        check(f"15#39(g) n={n}: x12+x13+x23<=1 facet", v and f, f"tight={nt}, rank={rk}")
    # (h) odd set of 5 in K5 and K6: sum over induced edges <= 2
    for n in (5, 6, 7):
        E, Mt = matchings(n); d = len(E)
        a = np.array([1. if max(e) < 5 else 0. for e in E])
        v, f, nt, rk = facet_test(Mt, a, 2, d)
        check(f"15#39(h) n={n}: 5-vertex odd set constraint (<=2) facet", v and f)
    # (b) strictness: x = 1/2 on triangle edges in K3 satisfies degree constraints but not pair constraint? check
    x = {(0, 1): .5, (0, 2): .5, (1, 2): .5}
    check("15#39(b) K3: x=1/2 on all edges meets degree<=1 and pair<=1 but violates x12+x13+x23<=1",
          all(x[(0,1)]+x[(0,2)] <= 1 for _ in [0]) and sum(x.values()) > 1)

# ---------------- Chapter 16 ----------------
def p16_10():
    # 1x1: c x^2 real >0 needs c real
    check("16#10 1x1 [i]: x^T M x = i x^2 not real for x=1", np.iscomplex(1j * 1 * 1))
    M = np.array([[1, 1j], [-1j, 1]])
    rng = np.random.default_rng(2); X = rng.normal(size=(10000, 2))
    q = np.einsum('ij,jk,ik->i', X, M, X)
    check("16#10 M=[[1,i],[-i,1]]: x^T M x = x1^2+x2^2 for real x (pd under Def 16.2)",
          np.allclose(q.imag, 0) and np.allclose(q.real, (X ** 2).sum(1)))
    z = np.array([1, 1j])
    check("16#10 same M with complex x=(1,i) and conjugate (Hermitian sense): z^H M z = 0 -> not Hermitian-pd",
          np.isclose(np.conj(z) @ M @ z, 0), np.conj(z) @ M @ z)
    Mp = np.array([[0, 1j], [-1j, 0]]); q = np.einsum('ij,jk,ik->i', X, Mp, X)
    check("16#10 [[0,i],[-i,0]]: x^T M x = 0 for all real x (psd, not pd)", np.allclose(q, 0))

def p16_14():
    xs = np.linspace(-1, 1, 2001)
    f = xs ** 4
    # strict convexity: strict midpoint inequality on random pairs
    rng = np.random.default_rng(3); a, b = rng.uniform(-1, 1, (2, 5000)); t = rng.uniform(0.01, .99, 5000)
    lhs = (t * a + (1 - t) * b) ** 4; rhs = t * a ** 4 + (1 - t) * b ** 4
    ok = np.all(lhs < rhs + 1e-15) and np.all((lhs < rhs) | np.isclose(a, b))
    check("16#14 x^4 strictly convex on (-1,1) (random chords)", ok)
    check("16#14 f''(0) = 12*0^2 = 0, not > 0", 12 * 0 ** 2 == 0)
    # n=2: x^4 + y^2 Hessian diag(12x^2, 2) singular on x=0
    check("16#14 n=2 x^4+y^2: Hessian at (0,y) = diag(0,2) not pd", np.linalg.eigvalsh(np.diag([0., 2.])).min() == 0)

def p16_15():
    g = np.round(np.arange(-2, 2.0001, 0.05), 10)
    a, b, c = np.meshgrid(g, g, g, indexing="ij"); a, b, c = a.ravel(), b.ravel(), c.ravel()
    keep = (a >= 0) & (c >= 0); a, b, c = a[keep], b[keep], c[keep]
    LtL = lambda: (a*a + b*b, b*c, c*c)       # book: M = L^T L, L=[[a,0],[b,c]]
    LLt = lambda: (a*a, a*b, b*b + c*c)       # standard: M = L L^T
    def sols(form, m11, m12, m22):
        p, q, r = form()
        k = np.isclose(p, m11) & np.isclose(q, m12) & np.isclose(r, m22)
        return sorted(set(zip(a[k], b[k], c[k])))
    for nm, form in (("book L^T L", LtL), ("standard L L^T", LLt)):
        check(f"16#15 [{nm}] 2x2 zero: only L=0 (grid)", sols(form, 0, 0, 0) == [(0, 0, 0)])
    check("16#15 [book L^T L] 2x2 ones: only L=[[0,0],[1,1]] (grid)", sols(LtL, 1, 1, 1) == [(0, 1, 1)], sols(LtL, 1, 1, 1))
    check("16#15 [standard] 2x2 ones: only L=[[1,0],[1,0]] (grid)", sols(LLt, 1, 1, 1) == [(1, 1, 0)], sols(LLt, 1, 1, 1))
    check("16#15 [standard] diag(1,0): only L=[[1,0],[0,0]] (grid)", sols(LLt, 1, 0, 0) == [(1, 0, 0)])
    sD = sols(LtL, 1, 0, 0)
    check("16#15 [book L^T L] diag(1,0): many grid solutions, all with c=0, a^2+b^2=1", len(sD) > 3 and all(t[2] == 0 for t in sD), sD)
    ok = all(np.allclose(np.array([[np.cos(t), 0], [np.sin(t), 0]]).T @ np.array([[np.cos(t), 0], [np.sin(t), 0]]), [[1, 0], [0, 0]])
             for t in np.linspace(-np.pi / 2, np.pi / 2, 50))
    check("16#15 [book] diag(1,0): L=[[cos t,0],[sin t,0]], |t|<=pi/2, all work (infinitely many)", ok)
    L3 = np.array([[0, 0, 0], [0, 0, 0], [1, 1, 1.]]); L3s = np.array([[1, 0, 0], [1, 0, 0], [1, 0, 0.]])
    check("16#15 3x3 ones: [[0,0,0],[0,0,0],[1,1,1]] for L^T L; rows (1,0,0) for L L^T",
          np.allclose(L3.T @ L3, 1) and np.allclose(L3s @ L3s.T, 1))

if __name__ == "__main__":
    for f in [p10_3, p10_4, p10_5, p10_9, p10_15, p15_19, p15_34, p15_38, p15_39, p16_10, p16_14, p16_15]:
        f()
    print(f"FAILURES: {FAIL}")
