"""Verification for batch 4 ladder cards:
Ch. 11 #11, #18, #29, #32, #33, #37 and Ch. 12 #11, #13, #17, #20, #34.
Run: python3 -I b04_checks.py   (needs numpy, scipy)"""
import itertools
import heapq
from math import comb, factorial, e as E_CONST
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog


def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond:
        ok.fails += 1
ok.fails = 0


# ---------------------------------------------------------------- helpers
def idet(M):
    """Exact integer determinant (Laplace), fine for n <= 6."""
    M = [list(r) for r in M]
    n = len(M)
    if n == 0:
        return 1
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    s = 0
    for j in range(n):
        if M[0][j]:
            minor = [r[:j] + r[j + 1:] for r in M[1:]]
            s += (-1) ** j * M[0][j] * idet(minor)
    return s


def is_TU(M):
    M = np.asarray(M)
    m, n = M.shape
    for k in range(1, min(m, n) + 1):
        for r in itertools.combinations(range(m), k):
            for c in itertools.combinations(range(n), k):
                if idet(M[np.ix_(r, c)].tolist()) not in (-1, 0, 1):
                    return False
    return True


def vertices(A, b, tol=1e-9):
    """Extreme points of {x : Ax <= b} by brute force."""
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
    return pts


def std_form_vertices(A, b, tol=1e-9):
    """Extreme points of {x >= 0 : Ax = b} via basic solutions (A any rank)."""
    A, b = np.asarray(A, float), np.asarray(b, float)
    m, n = A.shape
    r = np.linalg.matrix_rank(A)
    pts = []
    for cols in itertools.combinations(range(n), r):
        Ac = A[:, cols]
        if np.linalg.matrix_rank(Ac) < r:
            continue
        xs, *_ = np.linalg.lstsq(Ac, b, rcond=None)
        if np.linalg.norm(Ac @ xs - b) > 1e-7 or np.any(xs < -1e-9):
            continue
        x = np.zeros(n); x[list(cols)] = xs
        if not any(np.allclose(x, p) for p in pts):
            pts.append(x)
    return pts


def graphs_upto_iso(n):
    """One representative edge list per isomorphism class of simple graphs on n vertices."""
    pairs = list(itertools.combinations(range(n), 2))
    idx = {p: i for i, p in enumerate(pairs)}
    perms = list(itertools.permutations(range(n)))
    seen, reps = set(), []
    for mask in range(1 << len(pairs)):
        if mask in seen:
            continue
        E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        orbit = set()
        for p in perms:
            mm = 0
            for (u, v) in E:
                a, b2 = sorted((p[u], p[v]))
                mm |= 1 << idx[(a, b2)]
            orbit.add(mm)
        seen |= orbit
        reps.append(E)
    return reps


def connected(n, E):
    adj = {v: set() for v in range(n)}
    for u, v in E:
        adj[u].add(v); adj[v].add(u)
    seen, st = {0}, [0]
    while st:
        u = st.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w); st.append(w)
    return len(seen) == n


# ================================================================ Ch. 11
def p11_11():
    # exhaustive 2x2 and 3x3 over {-1,0,1}: TU & nonsingular => inverse integral and TU
    for n in (1, 2, 3):
        cnt = good = 0
        for ent in itertools.product((-1, 0, 1), repeat=n * n):
            B = np.array(ent).reshape(n, n)
            d = idet(B.tolist())
            if d == 0 or not is_TU(B):
                continue
            cnt += 1
            Binv = np.linalg.inv(B)
            Bi = np.rint(Binv).astype(int)
            good += np.allclose(Binv, Bi) and is_TU(Bi)
        ok(cnt == good and cnt > 0, f"11.11: all {cnt} nonsingular TU {n}x{n} {{-1,0,1}} matrices have TU inverse")
    # 4x4 and 5x5: reduced incidence matrices of random spanning trees (TU, nonsingular)
    rng = np.random.default_rng(11)
    good = True
    for trial in range(300):
        k = rng.integers(4, 6)   # matrix size; graph has k+1 nodes, k arcs forming a spanning tree
        A = np.zeros((k + 1, k), int)
        for j in range(1, k + 1):
            i = rng.integers(0, j)
            a, b = (i, j) if rng.random() < .5 else (j, i)
            A[a, j - 1] = 1; A[b, j - 1] = -1
        B = A[1:]
        if not is_TU(B) or idet(B.tolist()) not in (1, -1):
            good = False; break
        Bi = np.rint(np.linalg.inv(B)).astype(int)
        good &= np.allclose(np.linalg.inv(B), Bi) and is_TU(Bi)
    ok(good, "11.11: 300 random 4x4/5x5 reduced tree incidence matrices: inverse TU")
    # Jacobi identity check: minors of B^{-1} = +- complementary minors of B / det B (3x3 random TU)
    B = np.array([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    ok(is_TU(B) and np.array_equal(np.rint(np.linalg.inv(B)).astype(int), [[1, -1, 1], [0, 1, -1], [0, 0, 1]]),
       "11.11: 3x3 rung: B=[[1,1,0],[0,1,1],[0,0,1]] TU, B^-1=[[1,-1,1],[0,1,-1],[0,0,1]] (TU)")
    # trap: a non-TU nonsingular matrix with integer inverse (det 1) whose inverse is not TU
    C = np.array([[1, 1], [1, 2]])
    ok(idet(C.tolist()) == 1 and not is_TU(C) and not is_TU(np.rint(np.linalg.inv(C)).astype(int)),
       "11.11: det 1 alone is not enough: [[1,1],[1,2]] has integer inverse [[2,-1],[-1,1]], neither TU")


def flow_lp_mst(n, E, w, s=0):
    """Problem 11.18 formulation: bidirected arcs, supply n-1 at s, demand 1 elsewhere."""
    arcs = [(u, v) for (u, v) in E] + [(v, u) for (u, v) in E]
    cost = [w[i] for i in range(len(E))] * 2
    A = np.zeros((n, len(arcs)))
    for j, (u, v) in enumerate(arcs):
        A[u, j] = 1; A[v, j] = -1
    b = -np.ones(n); b[s] = n - 1
    r = linprog(cost, A_eq=A, b_eq=b, bounds=(0, None), method='highs-ds')
    x = r.x
    support = {frozenset(arcs[j]) for j in range(len(arcs)) if x[j] > 1e-9}
    return r.fun, support


def mst_cost(n, E, w):
    best = None
    for T in itertools.combinations(range(len(E)), n - 1):
        if connected(n, [E[i] for i in T]):
            c = sum(w[i] for i in T)
            best = c if best is None else min(best, c)
    return best


def dists(n, E, w, s=0):
    d = [float('inf')] * n; d[s] = 0
    for _ in range(n):
        for i, (u, v) in enumerate(E):
            d[v] = min(d[v], d[u] + w[i]); d[u] = min(d[u], d[v] + w[i])
    return d


def p11_18():
    # triangle rung
    E = [(0, 1), (0, 2), (1, 2)]; w = [2, 2, 1]
    val, sup = flow_lp_mst(3, E, w)
    sup_cost = sum(w[E.index(tuple(sorted(e)))] for e in sup)
    ok(abs(val - 4) < 1e-9 and sup == {frozenset((0, 1)), frozenset((0, 2))} and mst_cost(3, E, w) == 3,
       "11.18: triangle s=0, c(s,a)=c(s,b)=2, c(a,b)=1: flow optimum 4 uses {sa,sb} (cost 4); MST cost 3")
    # path P3 rung: right tree, wrong value
    E = [(0, 1), (1, 2)]; w = [1, 1]
    val, sup = flow_lp_mst(3, E, w)
    ok(abs(val - 3) < 1e-9 and mst_cost(3, E, w) == 2, "11.18: path s-a-b with costs 1,1: flow value 3 but tree cost 2")
    # exhaustive labelled connected graphs, n = 2,3,4, weights in {1,2}, s = vertex 0
    for n in (2, 3, 4):
        pairs = list(itertools.combinations(range(n), 2))
        inst = wrong_tree = wrong_tree_on_tree = val_is_dist = 0
        for k in range(n - 1, len(pairs) + 1):
            for E in itertools.combinations(pairs, k):
                if not connected(n, E):
                    continue
                for w in itertools.product((1, 2), repeat=k):
                    inst += 1
                    val, sup = flow_lp_mst(n, list(E), w)
                    sc = sum(w[E.index(tuple(sorted(e)))] for e in sup)
                    bad = sc > mst_cost(n, list(E), w)
                    wrong_tree += bad
                    if k == n - 1 and bad:
                        wrong_tree_on_tree += 1
                    val_is_dist += abs(val - sum(dists(n, list(E), w))) < 1e-9
        ok(val_is_dist == inst, f"11.18: n={n}: flow optimum = sum of shortest-path distances from s in all {inst} instances")
        ok(wrong_tree_on_tree == 0, f"11.18: n={n}: on trees the support is always the (unique) tree")
        if n == 2:
            ok(wrong_tree == 0, "11.18: n=2: never a wrong tree")
        else:
            ok(wrong_tree > 0, f"11.18: n={n}: wrong tree in {wrong_tree} of {inst} instances")
    # n = 4 cycle C4, n = 5 cycle C5, all equal costs: support is a spanning tree => MST, but value != tree cost
    for n in (4, 5):
        E = [(i, (i + 1) % n) for i in range(n)]
        E = [tuple(sorted(x)) for x in E]
        w = [1] * n
        val, sup = flow_lp_mst(n, E, w)
        ok(len(sup) == n - 1 and val > n - 1, f"11.18: C{n} unit costs: support is a spanning tree (an MST) but value {val:.0f} > {n-1}")
    # negative cost edge -> unbounded
    r = linprog([-1, -1], A_eq=[[1, -1], [-1, 1]], b_eq=[1, -1], bounds=(0, None), method='highs')
    ok(r.status == 3, "11.18: n=2 with cost -1: bidirected edge is a negative cycle, LP unbounded")


def p11_29():
    # kappa(1), kappa(2), kappa(3) exhaustively
    for n, want in ((1, 1), (2, 2), (3, 4)):
        best = max(abs(idet(np.array(ent).reshape(n, n).tolist())) for ent in itertools.product((-1, 0, 1), repeat=n * n))
        ok(best == want, f"29: kappa({n}) = {best} (exhaustive, expected {want})")
    # kappa(4) exhaustively: det = sum_j a_1j C_j; best first row gives sum |C_j|
    rows = np.array(list(itertools.product((-1, 0, 1), repeat=4)))
    blocks = np.array(list(itertools.product(range(81), repeat=3)))  # indices of 3 bottom rows
    R1, R2, R3 = rows[blocks[:, 0]], rows[blocks[:, 1]], rows[blocks[:, 2]]
    tot = np.zeros(len(blocks), dtype=np.int64)
    for j in range(4):
        cols = [c for c in range(4) if c != j]
        a, b, c = R1[:, cols], R2[:, cols], R3[:, cols]
        d = (a[:, 0] * (b[:, 1] * c[:, 2] - b[:, 2] * c[:, 1]) - a[:, 1] * (b[:, 0] * c[:, 2] - b[:, 2] * c[:, 0])
             + a[:, 2] * (b[:, 0] * c[:, 1] - b[:, 1] * c[:, 0]))
        tot += np.abs(d)
    ok(tot.max() == 16, f"29: kappa(4) = {tot.max()} (exhaustive over all 3^16 matrices via first-row expansion)")
    H = [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]
    ok(abs(idet(H)) == 16, "29: Hadamard H4 has |det| = 16 = 4^(4/2) (Hadamard bound)")
    M3 = [[1, 1, 0], [-1, 1, 1], [0, -1, 1]]
    M3b = [[1, 1, 1], [1, -1, 1], [1, 1, -1]]
    ok(abs(idet(M3b)) == 4, "29: a 3x3 witness [[1,1,1],[1,-1,1],[1,1,-1]] has det 4")
    # Fibonacci tridiagonal: 1 on diagonal and superdiagonal, -1 on subdiagonal: det = F(n+1)
    fib = [0, 1, 1]
    for i in range(3, 20):
        fib.append(fib[-1] + fib[-2])
    good = True
    for n in range(1, 12):
        T = [[1 if j in (i, i + 1) else (-1 if j == i - 1 else 0) for j in range(n)] for i in range(n)]
        good &= idet(T) == fib[n + 1]
    ok(good, "29: tridiagonal (1 diag, 1 super, -1 sub) has det F(n+1) >= F(n) for n=1..11")
    ok(idet(M3) == 3 == fib[4], "29: 3x3 tridiagonal rung has det 3 = F(4)")
    # upper bound: n! / (n/e)^(n+1) decreases to 0
    from math import lgamma, log, exp
    vals = [exp(lgamma(n + 1) - (n + 1) * (log(n) - 1)) for n in (5, 10, 100, 1000, 10 ** 4, 10 ** 6)]
    ok(all(vals[i] > vals[i + 1] for i in range(5)) and vals[-1] < 0.01,
       "29: n!/(n/e)^(n+1) decreases toward 0 (n=5..10^6; Stirling: ~ e*sqrt(2*pi*n)/n), so kappa(n) <= n! = o((n/e)^(n+1))")


def p11_32():
    def ass_matrix(n):
        A = np.zeros((2 * n, n * n))
        for i in range(n):
            for j in range(n):
                A[i, i * n + j] = 1; A[n + j, i * n + j] = 1
        return A

    def perms_avoiding(n, F):
        out = []
        for p in itertools.permutations(range(n)):
            if all((i * n + p[i]) not in F for i in range(n)):
                x = np.zeros(n * n)
                for i in range(n):
                    x[i * n + p[i]] = 1
                out.append(x)
        return out

    def same(P, Q):
        return len(P) == len(Q) and all(any(np.allclose(p, q) for q in Q) for p in P)

    for n in (1, 2, 3):
        A = ass_matrix(n); b = np.ones(2 * n)
        good = True
        for Fm in range(1 << (n * n)):
            F = {k for k in range(n * n) if Fm >> k & 1}
            keep = [k for k in range(n * n) if k not in F]
            V = []
            if keep:
                for v in std_form_vertices(A[:, keep], b):
                    x = np.zeros(n * n); x[keep] = v; V.append(x)
            good &= same(V, perms_avoiding(n, F))
        ok(good, f"32(a,b): n={n}: for all {1 << (n*n)} forbidden sets F, vertices of P with x_F=0 = permutation matrices avoiding F")
    rng = np.random.default_rng(32)
    n = 4; A = ass_matrix(n); b = np.ones(2 * n); good = True
    for _ in range(4):
        F = set(rng.choice(16, size=rng.integers(0, 8), replace=False).tolist())
        keep = [k for k in range(16) if k not in F]
        V = []
        for v in std_form_vertices(A[:, keep], b):
            x = np.zeros(16); x[keep] = v; V.append(x)
        good &= same(V, perms_avoiding(n, F))
    ok(good, "32(b): n=4, 4 random F: same statement")
    # (d) trap: LP relaxation of min max c_ij x_ij is not integral (n=2, all c=1)
    # vars x11,x12,x21,x22,z ; min z, z >= c_ij x_ij
    A_ub = np.hstack([np.eye(4), -np.ones((4, 1))])
    r = linprog([0, 0, 0, 0, 1], A_ub=A_ub, b_ub=np.zeros(4), A_eq=np.hstack([ass_matrix(2), np.zeros((4, 1))]),
                b_eq=np.ones(4), bounds=(0, None), method='highs')
    ok(abs(r.fun - 0.5) < 1e-9, "32(d): n=2, all c_ij=1: LP 'min z, z>=c_ij x_ij' gives 1/2 < 1 = true bottleneck value")
    # threshold algorithm = brute force on random instances
    good = True
    for _ in range(200):
        n = int(rng.integers(2, 5))
        c = rng.integers(0, 10, size=(n, n))
        F = set(rng.choice(n * n, size=rng.integers(0, n), replace=False).tolist())
        brute = min((max(c[i, p[i]] for i in range(n)) for p in itertools.permutations(range(n))
                     if all(i * n + p[i] not in F for i in range(n))), default=None)
        thr = None
        for t in sorted(set(c.flatten().tolist())):
            F2 = F | {i * n + j for i in range(n) for j in range(n) if c[i, j] > t}
            if any(all(i * n + p[i] not in F2 for i in range(n)) for p in itertools.permutations(range(n))):
                thr = t; break
        good &= brute == thr
    ok(good, "32(d): threshold (forbid c_ij > t, test feasibility) = brute-force bottleneck on 200 random instances")


def p11_33():
    # bullets 1-3 equivalent: exhaustive on 2x2, 2x3, 3x2 {-1,0,1}
    for (m, n) in ((2, 2), (2, 3), (3, 2)):
        good = True
        for ent in itertools.product((-1, 0, 1), repeat=m * n):
            A = np.array(ent).reshape(m, n)
            t = is_TU(A)
            good &= t == is_TU(A.T) == is_TU(np.hstack([A, np.eye(m, dtype=int)]))
        ok(good, f"33: {m}x{n}: A TU <=> A^T TU <=> [A|I] TU (all 3^{m*n})")
    # bullet 4 does NOT imply TU: A = [[1,2],[1,1]]
    A = np.array([[1, 2], [1, 1]])
    allint = True
    for b in itertools.product(range(-4, 5), repeat=2):
        for v in std_form_vertices(A, np.array(b, float)):
            allint &= np.allclose(v, np.rint(v))
    ok(allint and not is_TU(A), "33: A=[[1,2],[1,1]]: not TU, yet {x>=0: Ax=b} has only integer vertices for all b in [-4,4]^2")
    ok(np.allclose(np.linalg.inv(A), [[-1, 2], [1, -1]]), "33: reason: A is the only basis, det -1, A^-1 integer")
    # with entries in {-1,0,1}: search smallest full-row-rank counterexample (all bases |det|<=1, not TU)
    found = None
    for (m, n) in ((1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (2, 4), (3, 3)):
        for ent in itertools.product((-1, 0, 1), repeat=m * n):
            A2 = np.array(ent).reshape(m, n)
            if np.linalg.matrix_rank(A2) < m:
                continue
            bases_ok = all(idet(A2[:, list(c)].tolist()) in (-1, 0, 1) for c in itertools.combinations(range(n), m))
            if bases_ok and not is_TU(A2):
                found = (m, n, A2); break
        if found:
            break
    ok(found is not None and (found[0], found[1]) == (3, 3), f"33: smallest {{-1,0,1}} full-row-rank counterexample has size {found[0]}x{found[1]}: {found[2].tolist()}")
    A3 = found[2]
    allint = True
    for b in itertools.product(range(-2, 3), repeat=3):
        for v in std_form_vertices(A3, np.array(b, float)):
            allint &= np.allclose(v, np.rint(v))
    ok(allint, "33: that 3x3 matrix: all vertices of {x>=0: Ax=b} integer for b in [-2,2]^3")
    A4 = np.array([[1, 1, 1], [1, 1, 0], [1, 0, -1]])
    ok(abs(idet(A4.tolist())) == 1 and idet([[1, 1], [1, -1]]) == -2 and not is_TU(A4),
       "33: row-signed version [[1,1,1],[1,1,0],[1,0,-1]]: det -1 (only basis), but rows{1,3} x cols{1,3} minor = -2")
    # correct version: {x >= 0 : Ax <= b} (Hoffman-Kruskal) has a fractional vertex for A=[[1,2],[1,1]], b=(1,1)
    V = vertices(np.vstack([A, -np.eye(2)]), np.array([1, 1, 0, 0.]))
    ok(any(not np.allclose(v, np.rint(v)) for v in V), "33: inequality form {x>=0: Ax<=b}, b=(1,1): fractional vertex (0,1/2)")


def p11_37():
    def mlp_vertices(n, E):
        if not E:
            return [np.zeros(0)]
        M = np.zeros((n, len(E)))
        for j, (u, v) in enumerate(E):
            M[u, j] = M[v, j] = 1
        A = np.vstack([M, -np.eye(len(E))]); b = np.concatenate([np.ones(n), np.zeros(len(E))])
        return vertices(A, b)

    for n in (2, 3, 4, 5):
        reps = graphs_upto_iso(n)
        good = True; frac_graphs = 0
        for E in reps:
            V = mlp_vertices(n, E)
            good &= all(np.allclose(2 * v, np.rint(2 * v)) for v in V)
            frac_graphs += any(not np.allclose(v, np.rint(v)) for v in V)
        ok(good, f"37: n={n}: every vertex of the matching LP polytope is half-integral, all {len(reps)} graphs up to isomorphism ({frac_graphs} have a fractional vertex)")
    # n = 6: random graphs, HiGHS simplex vertex for all-ones and random objectives
    rng = np.random.default_rng(37); good = True
    pairs = list(itertools.combinations(range(6), 2))
    for _ in range(300):
        E = [p for p in pairs if rng.random() < .5]
        if not E:
            continue
        M = np.zeros((6, len(E)))
        for j, (u, v) in enumerate(E):
            M[u, j] = M[v, j] = 1
        c = -np.ones(len(E)) if rng.random() < .5 else -rng.random(len(E))
        r = linprog(c, A_ub=M, b_ub=np.ones(6), bounds=(0, None), method='highs-ds')
        good &= np.allclose(2 * r.x, np.rint(2 * r.x), atol=1e-7)
    ok(good, "37: n=6: 300 random graphs, simplex optimal vertex is half-integral")
    # triangle and two disjoint triangles (even n with fractional optimum)
    for n, E, opt in ((3, [(0, 1), (1, 2), (0, 2)], 1.5), (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)], 3.0)):
        M = np.zeros((n, len(E)))
        for j, (u, v) in enumerate(E):
            M[u, j] = M[v, j] = 1
        r = linprog(-np.ones(len(E)), A_ub=M, b_ub=np.ones(n), bounds=(0, None), method='highs')
        ok(abs(-r.fun - opt) < 1e-9, f"37: n={n} ({'triangle' if n == 3 else 'two triangles'}): LP optimum {opt}, max matching {int(opt)}")
        half = np.full(len(E), 0.5)
        ok(np.all(M @ half <= 1 + 1e-12) and abs(half.sum() - opt) < 1e-12, f"37: n={n}: x_e = 1/2 on every edge is also optimal (fractional optimum)")
    # double-cover construction gives a half-integral optimum: check on all graphs n<=5
    good = True
    for n in (3, 4, 5):
        for E in graphs_upto_iso(n):
            if not E:
                continue
            M = np.zeros((n, len(E)))
            for j, (u, v) in enumerate(E):
                M[u, j] = M[v, j] = 1
            lpopt = -linprog(-np.ones(len(E)), A_ub=M, b_ub=np.ones(n), bounds=(0, None), method='highs').fun
            # bipartite double cover: left copies u, right copies v'; edges (u,v') and (v,u')
            arcs = [(u, v) for u, v in E] + [(v, u) for u, v in E]
            B = np.zeros((2 * n, len(arcs)))
            for j, (u, v) in enumerate(arcs):
                B[u, j] = 1; B[n + v, j] = 1
            r = linprog(-np.ones(len(arcs)), A_ub=B, b_ub=np.ones(2 * n), bounds=(0, None), method='highs-ds')
            y = np.rint(r.x)
            x = (y[:len(E)] + y[len(E):]) / 2
            good &= np.allclose(r.x, y) and np.all(M @ x <= 1 + 1e-9) and abs(x.sum() - lpopt) < 1e-9
    ok(good, "37: double-cover construction x_uv=(y_uv'+y_vu')/2 gives a feasible half-integral optimum, all graphs n=3..5")


# ================================================================ Ch. 12
def dijkstra_book(n, arcs, s):
    """Algorithm 12.6.1: relax only arcs into temporary nodes. Returns labels and order of permanent labels."""
    INF = float('inf')
    pi = [INF] * n; pi[s] = 0
    perm = [False] * n; order = []
    out = {v: [] for v in range(n)}
    for (u, v, w) in arcs:
        out[u].append((v, w))
    while True:
        cand = [v for v in range(n) if not perm[v]]
        if not cand:
            break
        u = min(cand, key=lambda v: pi[v])
        if pi[u] == INF:
            break
        for (j, w) in out[u]:
            if not perm[j] and pi[u] + w < pi[j]:
                pi[j] = pi[u] + w
        perm[u] = True; order.append(pi[u])
    return pi, order


def simple_paths(n, arcs, s, t):
    out = {v: [] for v in range(n)}
    for (u, v, w) in arcs:
        out[u].append((v, w))
    res = []

    def dfs(u, seen, L):
        if u == t:
            res.append(L); return
        for v, w in out[u]:
            if v not in seen:
                dfs(v, seen | {v}, L + w)
    dfs(s, {s}, 0)
    return res


def reach(n, arcs, s):
    out = {v: [] for v in range(n)}
    for (u, v, w) in arcs:
        out[u].append(v)
    seen, st = {s}, [s]
    while st:
        u = st.pop()
        for v in out[u]:
            if v not in seen:
                seen.add(v); st.append(v)
    return seen


def neg_cycle_nodes(n, arcs):
    """Nodes lying on some negative cycle (Floyd-Warshall diagonal)."""
    INF = float('inf')
    d = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for (u, v, w) in arcs:
        d[u][v] = min(d[u][v], w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return {i for i in range(n) if d[i][i] < 0}


def p12_11():
    # 3-node rung, simple-path reading: s=0, a=1, t=2; cycle s->a->s of length -1
    arcs = [(0, 1, 1), (1, 0, -2), (1, 2, 1)]
    pi, _ = dijkstra_book(3, arcs, 0)
    ok(neg_cycle_nodes(3, arcs) == {0, 1} and pi[2] == min(simple_paths(3, arcs, 0, 2)) == 2,
       "12.11: 3 nodes s->a(1), a->s(-2), a->t(1): negative cycle, Dijkstra pi_t = 2 = shortest simple s-t path")
    # 4-node rung, walk reading: cycle a<->b unreachable from s
    arcs = [(0, 3, 1), (1, 2, -1), (2, 1, -1)]
    pi, _ = dijkstra_book(4, arcs, 0)
    ok(neg_cycle_nodes(4, arcs) == {1, 2} and pi[3] == 1 and pi[1] == pi[2] == float('inf'),
       "12.11: 4 nodes s->t(1), a<->b(-1,-1): negative cycle unreachable, Dijkstra gives the correct optimum 1 (others infinite)")
    # variant: cycle reachable from s but cannot reach t
    arcs = [(0, 3, 1), (0, 1, 5), (1, 2, -3), (2, 1, -3)]
    pi, _ = dijkstra_book(4, arcs, 0)
    ok(pi[3] == 1 and 3 not in reach(4, arcs, 1), "12.11: s->t(1), s->a(5), a<->b(-3,-3): cycle reachable but cannot reach t; Dijkstra pi_t=1 correct")
    # exhaustive: on 3 nodes, any negative cycle with t reachable from s lies on an s-t walk (so the s-t optimum is unbounded)
    pairs = [(i, j) for i in range(3) for j in range(3) if i != j]
    good = True; cnt = 0
    for mask in range(1 << 6):
        A = [pairs[k] for k in range(6) if mask >> k & 1]
        for ws in itertools.product((-2, -1, 1, 2), repeat=len(A)):
            arcs = [(u, v, w) for (u, v), w in zip(A, ws)]
            C = neg_cycle_nodes(3, arcs)
            if not C or 2 not in reach(3, arcs, 0):
                continue
            cnt += 1
            good &= any(c in reach(3, arcs, 0) and 2 in reach(3, arcs, c) for c in C)
    ok(good, f"12.11: all {cnt} 3-node instances (weights in {{-2,-1,1,2}}) with a negative cycle and an s-t path have an unbounded s-t walk")


def p12_13():
    def count_grid(m, n, pad=2):
        xs = range(min(0, m) - pad, max(0, m) + pad + 1)
        ys = range(min(0, n) - pad, max(0, n) + pad + 1)
        nodes = [(x, y) for x in xs for y in ys]
        S = set(nodes)
        dist = {(0, 0): 0}; cnt = {(0, 0): 1}; frontier = [(0, 0)]
        while frontier:
            nxt = []
            for (x, y) in frontier:
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + d[0], y + d[1])
                    if q not in S:
                        continue
                    if q not in dist:
                        dist[q] = dist[(x, y)] + 1; cnt[q] = 0; nxt.append(q)
                    if dist[q] == dist[(x, y)] + 1:
                        cnt[q] += cnt[(x, y)]
            frontier = nxt
        return cnt[(m, n)], dist[(m, n)]
    good = True
    for m in range(0, 6):
        for n in range(0, 6):
            c, d = count_grid(m, n)
            good &= c == comb(m + n, m) and d == m + n
    ok(good, "12.13: BFS path counting on the grid graph = C(m+n, m), length m+n, for 0<=m,n<=5")
    ok(count_grid(-2, 3)[0] == comb(5, 2), "12.13: negative coordinates: (0,0)->(-2,3) gives C(5,2)=10")
    ok([count_grid(1, 1)[0], count_grid(2, 1)[0], count_grid(2, 2)[0], count_grid(3, 2)[0], count_grid(3, 3)[0], count_grid(0, 4)[0]] == [2, 3, 6, 10, 20, 1],
       "12.13: rungs (1,1),(2,1),(2,2),(3,2),(3,3),(0,4) give 2,3,6,10,20,1")
    # 3D climb (Problem 16): multinomial
    from functools import lru_cache

    @lru_cache(None)
    def f(p):
        if all(c == 0 for c in p):
            return 1
        return sum(f(p[:i] + (p[i] - 1,) + p[i + 1:]) for i in range(3) if p[i] > 0)
    ok(all(f((a, b, c)) == factorial(a + b + c) // (factorial(a) * factorial(b) * factorial(c))
           for a in range(4) for b in range(4) for c in range(4)), "12.13/16: 3D monotone count = (m+n+t)!/(m!n!t!) for 0..3")


def p12_17():
    INF = float('inf')

    def solve_dual(n, arcs, s, t, extra_obj=None, lb=-50, ub=50):
        # variables pi_0..pi_{n-1}; max pi_s s.t. pi_i - pi_j <= w_ij, pi_t = 0
        A = []; b = []
        for (i, j, w) in arcs:
            row = np.zeros(n); row[i] += 1; row[j] -= 1
            A.append(row); b.append(w)
        Aeq = np.zeros((1, n)); Aeq[0, t] = 1
        c = np.zeros(n); c[s] = -1
        r = linprog(c, A_ub=np.array(A), b_ub=b, A_eq=Aeq, b_eq=[0], bounds=(lb, ub), method='highs')
        if extra_obj is None:
            return r
        Aeq2 = np.vstack([Aeq, -c]); beq2 = [0, -r.fun]
        A.append(c); b.append(r.fun + 1e-9)  # keep pi_s optimal (tolerant)
        Aeq2 = Aeq; beq2 = [0]
        return linprog(extra_obj, A_ub=np.array(A), b_ub=b, A_eq=Aeq2, b_eq=beq2, bounds=(lb, ub), method='highs')

    def dist_to_t(n, arcs, t):
        d = [INF] * n; d[t] = 0
        for _ in range(n):
            for (i, j, w) in arcs:
                if d[j] + w < d[i]:
                    d[i] = d[j] + w
        return d

    # book's 3-node question: s=0, a=1, t=2; s->t 1, s->a 5, a->t 1. Basic optimal dual with pi_a = -4.
    arcs = [(0, 2, 1), (0, 1, 5), (1, 2, 1)]
    # basic dual solutions: 2 free vars (pi_s, pi_a); pick 2 tight arcs
    sols = []
    for pr in itertools.combinations(arcs, 2):
        A = np.array([[1 if i == 0 else 0, 1 if i == 1 else 0] for (i, j, w) in pr], float)
        A = np.array([[(i == 0) - (j == 0), (i == 1) - (j == 1)] for (i, j, w) in pr], float)
        if abs(np.linalg.det(A)) < 1e-9:
            continue
        x = np.linalg.solve(A, [w for (_, _, w) in pr])
        pi = [x[0], x[1], 0]
        if all(pi[i] - pi[j] <= w + 1e-9 for (i, j, w) in arcs):
            sols.append(tuple(np.round(pi, 9)))
    ok((1, -4, 0) in sols and (1, 1, 0) in sols, "12.17: 3-node example: basic optimal duals (1,1,0) and (1,-4,0); pi_a=-4 != d(a,t)=1")
    # random graphs without negative cycles (potential-shifted weights), n = 3..6
    rng = np.random.default_rng(17); good_i = good_ii = True; neg_arcs = 0
    for trial in range(300):
        n = int(rng.integers(3, 7))
        p = rng.integers(-4, 5, size=n)
        arcs = []
        for i in range(n):
            for j in range(n):
                if i != j and rng.random() < .45:
                    w = int(rng.integers(0, 6) + p[i] - p[j])  # reduced cost >= 0 => no negative cycle
                    arcs.append((i, j, w)); neg_arcs += w < 0
        s, t = 0, n - 1
        d = dist_to_t(n, arcs, t)
        if d[s] == INF:
            continue
        r = solve_dual(n, arcs, s, t)
        good_ii &= abs(-r.fun - d[s]) < 1e-7
        # (ii): pi = d (where finite) is feasible when all nodes reach t
        if all(x < INF for x in d):
            good_ii &= all(d[i] - d[j] <= w + 1e-9 for (i, j, w) in arcs)
        # (i): random optimal duals; tight-arc path from s to t whose nodes have pi = d
        for _ in range(3):
            rr = solve_dual(n, arcs, s, t, extra_obj=rng.normal(size=n))
            pi = rr.x
            out = {v: [] for v in range(n)}
            for (i, j, w) in arcs:
                if abs(pi[i] - pi[j] - w) < 1e-7 and abs(pi[i] - d[i]) < 1e-7 and abs(pi[j] - d[j]) < 1e-7:
                    out[i].append(j)
            seen, st = {s}, [s]
            while st:
                u = st.pop()
                for v in out[u]:
                    if v not in seen:
                        seen.add(v); st.append(v)
            good_i &= (t in seen) and abs(pi[s] - d[s]) < 1e-7
    ok(good_i, "12.17(i): 300 random graphs (no negative cycles, some negative arcs), 3 random optimal duals each: a tight s-t path with pi_i = d(i,t) exists")
    ok(good_ii, "12.17(ii): same graphs: LP value = d(s,t) and pi_i = d(i,t) is dual feasible whenever every node reaches t")
    ok(neg_arcs > 0, f"12.17: the random instances include {neg_arcs} negative arcs")


def p12_20():
    def count_dp(n, A, s, t):
        N = [0] * n; N[s] = 1
        for v in range(n):              # nodes are numbered in topological order
            for (u, w) in A:
                if w == v:
                    N[v] += N[u]
        return N[t]

    def count_brute(n, A, s, t):
        out = {v: [] for v in range(n)}
        for u, v in A:
            out[u].append(v)
        def f(u):
            return 1 if u == t else sum(f(v) for v in out[u])
        return f(s)

    for n in (2, 3, 4, 5):
        pairs = list(itertools.combinations(range(n), 2))
        good = all(count_dp(n, [pairs[k] for k in range(len(pairs)) if m >> k & 1], 0, n - 1)
                   == count_brute(n, [pairs[k] for k in range(len(pairs)) if m >> k & 1], 0, n - 1)
                   for m in range(1 << len(pairs)))
        ok(good, f"12.20: n={n}: DP count = brute-force count on all {1 << len(pairs)} DAGs with nodes in topological order")
    ok(all(count_brute(n, list(itertools.combinations(range(n), 2)), 0, n - 1) == 2 ** (n - 2) for n in range(2, 11)),
       "12.20: complete DAG (transitive tournament) on n nodes: 2^(n-2) paths from first to last, n=2..10")
    for k in range(1, 6):
        A = []
        for i in range(k):   # diamond i: nodes 3i -> 3i+1, 3i+2 -> 3i+3
            a = 3 * i
            A += [(a, a + 1), (a, a + 2), (a + 1, a + 3), (a + 2, a + 3)]
        nn = 3 * k + 1
        if count_brute(nn, A, 0, nn - 1) != 2 ** k:
            ok(False, "12.20: diamond chain"); break
    else:
        ok(True, "12.20: chain of k diamonds (3k+1 nodes, 4k arcs) has 2^k s-t paths, k=1..5")


def p12_34():
    rng = np.random.default_rng(34); good = True
    for _ in range(500):
        n = int(rng.integers(3, 8))
        arcs = [(i, j, int(rng.integers(0, 10))) for i in range(n) for j in range(n) if i != j and rng.random() < .4]
        _, order = dijkstra_book(n, arcs, 0)
        good &= all(order[i] <= order[i + 1] for i in range(len(order) - 1))
    ok(good, "12.34(a): 500 random graphs with w>=0: permanent labels are nondecreasing (alpha_i <= alpha_{i+1})")
    _, order = dijkstra_book(3, [(0, 1, 1), (0, 2, 2)], 0)
    ok(order == [0, 1, 2], "12.34(a): star s->a(1), s->b(2): alpha = 0,1,2, so 'alpha_i >= alpha_{i+1}' as printed is false")
    _, order = dijkstra_book(4, [(0, 1, 1), (0, 2, 2), (2, 3, -5)], 0)
    ok(order == [0, 1, 2, -3], "12.34(a): with a negative arc s->a(1), s->b(2), b->c(-5): alpha = 0,1,2,-3 (monotonicity fails)")
    _, order = dijkstra_book(3, [(0, 1, 0), (1, 2, 0)], 0)
    ok(order == [0, 0, 0], "12.34(a): zero-weight arcs give ties alpha_i = alpha_{i+1}")

    def dial(n, arcs, s, W):
        INF = float('inf')
        pi = [INF] * n; pi[s] = 0
        out = {v: [] for v in range(n)}
        for u, v, w in arcs:
            out[u].append((v, w))
        buckets = [[] for _ in range((n - 1) * W + 1)]
        buckets[0].append(s); done = [False] * n
        for k in range(len(buckets)):
            for u in buckets[k]:
                if done[u] or pi[u] != k:
                    continue
                done[u] = True
                for v, w in out[u]:
                    if pi[u] + w < pi[v]:
                        pi[v] = pi[u] + w; buckets[pi[v]].append(v)
        return pi
    good = True
    for _ in range(300):
        n = int(rng.integers(2, 8)); W = int(rng.integers(1, 6))
        arcs = [(i, j, int(rng.integers(0, W + 1))) for i in range(n) for j in range(n) if i != j and rng.random() < .4]
        good &= dial(n, arcs, 0, W) == dijkstra_book(n, arcs, 0)[0]
    ok(good, "12.34(b): bucket (Dial) algorithm with (|V|-1)W+1 buckets matches Dijkstra on 300 random graphs")


if __name__ == '__main__':
    for f in [p11_11, p11_18, p11_29, p11_32, p11_33, p11_37, p12_11, p12_13, p12_17, p12_20, p12_34]:
        f()
    print(f"FAILURES: {ok.fails}")
