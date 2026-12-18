"""
small_case_lab.py  --  companion to the "Simplify-First" tutor (IE 6661, Tovey's
Linear Optimization and Duality).

Purpose
-------
The tutor tells students to shrink a problem (n = 1, 2, 3; small graphs with
both even and odd sizes; tiny matrices) and look for a pattern. Language models
make arithmetic mistakes on exactly these small cases, so every small-case
claim the tutor makes should be checkable by brute force. This file does that
checking.

Each section matches one book exercise used in the demo. Run everything with
    python3 small_case_lab.py
or import single functions. Requires numpy, scipy (networkx not needed).
"""

from itertools import combinations, product
from math import comb, factorial

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull


# ---------------------------------------------------------------------------
# Generic helpers: vertices of a small polyhedron {x : Ax <= b}
# ---------------------------------------------------------------------------
def vertices(A, b, tol=1e-9):
    """All extreme points of {x : Ax <= b} by brute force over n-subsets of
    rows (Tovey Prop. 4.4.2: n linearly independent binding constraints)."""
    A, b = np.asarray(A, float), np.asarray(b, float)
    m, n = A.shape
    pts = []
    for rows in combinations(range(m), n):
        S = A[list(rows)]
        if abs(np.linalg.det(S)) < tol:
            continue
        x = np.linalg.solve(S, b[list(rows)])
        if np.all(A @ x <= b + 1e-7) and not any(np.allclose(x, p) for p in pts):
            pts.append(x)
    return np.array(pts)


def n_binding(A, b, x, tol=1e-7):
    return int(np.sum(np.abs(np.asarray(A) @ x - b) < tol))


# ---------------------------------------------------------------------------
# Ch.4 Problem 53: polar T(P) = {pi : pi.x <= 1 for all x in P} of the cube C_n
# ---------------------------------------------------------------------------
def cube_polar_report(n):
    """C_n = [-1,1]^n. Its polar is the cross-polytope {sum |pi_i| <= 1}.
    Returns (#vertices, #facets) of C_n and of T(C_n)."""
    # cube: 2n facets, 2^n vertices
    A_cube = np.vstack([np.eye(n), -np.eye(n)])
    b_cube = np.ones(2 * n)
    V_cube = vertices(A_cube, b_cube)
    # polar: one inequality pi.v <= 1 for every cube vertex v
    A_pol = V_cube
    b_pol = np.ones(len(V_cube))
    V_pol = vertices(A_pol, b_pol)
    return {
        "n": n,
        "cube_vertices": len(V_cube), "cube_facets": 2 * n,
        "polar_vertices": len(V_pol), "polar_facets": len(V_cube),
        "polar_vertex_list": sorted(map(tuple, V_pol.round(6))),
    }


# ---------------------------------------------------------------------------
# Ch.11 Problem 26: matching LP on cycles -- even vs odd number of vertices
# ---------------------------------------------------------------------------
def matching_lp_on_cycle(k):
    """max sum x_e s.t. sum_{e ∋ v} x_e <= 1, x >= 0 on the cycle C_k.
    Returns (LP optimum, max integer matching size, LP solution)."""
    edges = [(i, (i + 1) % k) for i in range(k)]
    A = np.zeros((k, k))
    for j, (u, v) in enumerate(edges):
        A[u, j] = A[v, j] = 1
    res = linprog(-np.ones(k), A_ub=A, b_ub=np.ones(k), bounds=(0, None), method="highs")
    return -res.fun, k // 2, res.x


def matching_lp_on_path(k):
    """Same LP on the path with k vertices (a tree: always integral)."""
    edges = [(i, i + 1) for i in range(k - 1)]
    A = np.zeros((k, len(edges)))
    for j, (u, v) in enumerate(edges):
        A[u, j] = A[v, j] = 1
    res = linprog(-np.ones(len(edges)), A_ub=A, b_ub=np.ones(k), bounds=(0, None), method="highs")
    return -res.fun, k // 2


# ---------------------------------------------------------------------------
# Ch.12 Problems 13 & 16: number of shortest lattice paths
# ---------------------------------------------------------------------------
def grid_paths_bruteforce(dims):
    """Count monotone paths from origin to `dims` by dynamic programming."""
    from functools import lru_cache

    @lru_cache(None)
    def f(p):
        if all(c == 0 for c in p):
            return 1
        return sum(f(p[:i] + (p[i] - 1,) + p[i + 1:]) for i in range(len(p)) if p[i] > 0)

    return f(tuple(dims))


def grid_paths_formula(dims):
    out = factorial(sum(dims))
    for d in dims:
        out //= factorial(d)
    return out


# ---------------------------------------------------------------------------
# Ch.11 Problem 14: how many 2x2 {-1,0,1} matrices are totally unimodular?
# ---------------------------------------------------------------------------
def is_TU(M):
    M = np.asarray(M)
    m, n = M.shape
    for k in range(1, min(m, n) + 1):
        for r in combinations(range(m), k):
            for c in combinations(range(n), k):
                d = round(np.linalg.det(M[np.ix_(r, c)]))
                if d not in (-1, 0, 1):
                    return False
    return True


def count_TU(n):
    vals = (-1, 0, 1)
    total = tu = 0
    for entries in product(vals, repeat=n * n):
        total += 1
        tu += is_TU(np.array(entries).reshape(n, n))
    return tu, total


# ---------------------------------------------------------------------------
# Ch.11 Problem 29: kappa(n) = max det of n x n {-1,0,1} matrix
# ---------------------------------------------------------------------------
def kappa(n):
    best = 0
    for entries in product((-1, 0, 1), repeat=n * n):
        best = max(best, round(abs(np.linalg.det(np.array(entries).reshape(n, n)))))
    return best


# ---------------------------------------------------------------------------
# Ch.13 Problems 13, 18, 19: maximum antichains in the subset lattice of {1..n}
# ---------------------------------------------------------------------------
def max_antichains(n):
    """Return (size of largest antichain, number of largest antichains) for the
    subsets of {1..n} ordered by inclusion. Exhaustive; fine for n <= 4."""
    sets = list(range(1 << n))           # bitmask subsets
    N = len(sets)
    comparable = [[(a & b) == a or (a & b) == b for b in sets] for a in sets]
    best, count = 0, 0
    # search over all families via simple backtracking
    def rec(i, chosen):
        nonlocal best, count
        if i == N:
            s = len(chosen)
            if s > best:
                best, count = s, 1
            elif s == best:
                count += 1
            return
        if len(chosen) + (N - i) < best:          # cannot beat best
            return
        if all(not comparable[i][j] for j in chosen):
            rec(i + 1, chosen + [i])
        rec(i + 1, chosen)
    rec(0, [])
    return best, count


# ---------------------------------------------------------------------------
# Ch.2 Problem 32: "least angle" rule works in 2D, fails in 3D
# ---------------------------------------------------------------------------
def least_angle_test(normals, c):
    """Polytope {x : a_i.x <= 1}. Rule under test: 'the constraint whose normal
    makes the least angle with c is binding at the optimum of max c.x'.
    Returns (rule holds?, details)."""
    A = np.asarray(normals, float)
    b = np.ones(len(A))
    res = linprog(-np.asarray(c, float), A_ub=A, b_ub=b, bounds=(None, None), method="highs")
    x = res.x
    cosines = A @ c / (np.linalg.norm(A, axis=1) * np.linalg.norm(c))
    i_star = int(np.argmax(cosines))
    binding = set(np.where(np.abs(A @ x - b) < 1e-7)[0])
    return i_star in binding, {"x_opt": x.round(4), "least_angle_row": i_star,
                               "binding_rows": sorted(binding)}


def search_3d_counterexample(seed=0, tries=20000):
    """Random 3D polytopes until the least-angle rule fails on a FACET
    (nonredundant constraint) -- avoids cheating with redundant rows."""
    rng = np.random.default_rng(seed)
    for _ in range(tries):
        A = rng.normal(size=(6, 3))
        c = rng.normal(size=3)
        # bounded and every row a facet?
        try:
            V = vertices(A, np.ones(6))
            if len(V) < 4:
                continue
            hull = ConvexHull(V)
        except Exception:
            continue
        if len(hull.equations) and not all(
            np.sum(np.abs(V @ A[i] - 1) < 1e-7) >= 3 for i in range(6)
        ):
            continue
        res = linprog(-c, A_ub=A, b_ub=np.ones(6), bounds=(None, None), method="highs")
        if res.status != 0:
            continue
        ok, info = least_angle_test(A, c)
        if not ok:
            return A.round(3), c.round(3), info
    return None


def least_angle_2d_check(trials=2000, seed=1):
    """Empirical check that the rule never fails for 2D polygons (facets only)."""
    rng = np.random.default_rng(seed)
    fails = 0
    for _ in range(trials):
        k = rng.integers(3, 8)
        ang = np.sort(rng.uniform(0, 2 * np.pi, k))
        A = np.c_[np.cos(ang), np.sin(ang)] * rng.uniform(0.5, 2, (k, 1))
        V = vertices(A, np.ones(k))
        if len(V) < 3:
            continue
        if not all(np.sum(np.abs(V @ A[i] - 1) < 1e-7) >= 2 for i in range(k)):
            continue          # skip polygons with redundant rows
        c = rng.normal(size=2)
        res = linprog(-c, A_ub=A, b_ub=np.ones(k), bounds=(None, None), method="highs")
        if res.status != 0:
            continue
        ok, _ = least_angle_test(A, c)
        fails += (not ok)
    return fails


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("== Ch.4 #53  polar of the cube ==")
    for n in (1, 2, 3):
        r = cube_polar_report(n)
        print(f"n={n}: cube {r['cube_vertices']} vertices / {r['cube_facets']} facets ; "
              f"polar {r['polar_vertices']} vertices / {r['polar_facets']} facets")
    print("   n=3 polar vertices:", cube_polar_report(3)["polar_vertex_list"])

    print("\n== Ch.11 #26  matching LP: cycles (even vs odd) and paths ==")
    for k in range(3, 9):
        lp, ip, x = matching_lp_on_cycle(k)
        print(f"C_{k} ({'odd ' if k % 2 else 'even'}): LP={lp:.2f}  integer={ip}  "
              f"{'GAP' if lp > ip + 1e-9 else 'no gap'}   x={np.round(x, 2)}")
    for k in range(2, 7):
        lp, ip = matching_lp_on_path(k)
        print(f"P_{k}: LP={lp:.2f} integer={ip}")

    print("\n== Ch.12 #13/#16  shortest lattice paths ==")
    for d in [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (1, 1, 1), (2, 1, 1), (2, 2, 2)]:
        print(d, grid_paths_bruteforce(d), "formula:", grid_paths_formula(d))

    print("\n== Ch.11 #14  TU matrices ==")
    print("1x1:", count_TU(1), "  2x2:", count_TU(2), "  3x3:", count_TU(3))

    print("\n== Ch.11 #29  kappa(n) ==")
    print("kappa(1..3) =", [kappa(n) for n in (1, 2, 3)])

    print("\n== Ch.13 #13/#18  maximum antichains in subsets of {1..n} ==")
    for n in (1, 2, 3, 4):
        size, cnt = max_antichains(n)
        print(f"n={n} ({'odd ' if n % 2 else 'even'}): largest antichain {size} "
              f"(= C({n},{n//2})={comb(n, n//2)}), number of largest antichains: {cnt}")

    print("\n== Ch.2 #32  least-angle rule ==")
    print("2D failures on 2000 random polygons:", least_angle_2d_check())
    # Clean 3D counterexample: a tetrahedron {x : a_i . x <= 1}, c = (0,1,2).
    # Optimum is the vertex (-11/9, 5/3, 1/9) where rows 2,3,4 bind; but the
    # least-angle normal is row 1 = (1,0,1), the facet OPPOSITE that vertex.
    TET = [[1, 0, 1], [2, 2, 1], [-1, 0, -2], [-2, -1, 2]]
    print("3D tetrahedron counterexample:", least_angle_test(TET, np.array([0, 1, 2.0])))
    print("random 3D counterexample:", search_3d_counterexample())
