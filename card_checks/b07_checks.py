"""Batch 7 checks: Ch.7 #5,#9,#10,#12,#16; Ch.9 #9,#18,#20,#31,#37."""
import itertools, math
import numpy as np
from scipy.optimize import linprog
F = 0
def ok(c, msg):
    global F
    print(("PASS " if c else "FAIL ") + msg)
    if not c: F += 1

def lpmax(c, A, b, bounds=None):
    """max c.x s.t. Ax<=b; returns (status, value, duals)."""
    r = linprog(-np.array(c, float), A_ub=np.array(A, float), b_ub=np.array(b, float),
                bounds=bounds if bounds else [(0, None)] * len(c), method="highs")
    if r.status == 0:
        return "opt", -r.fun, -r.ineqlin.marginals
    return {2: "infeasible", 3: "unbounded"}.get(r.status, str(r.status)), None, None

# ---------------- Chapter 7 ----------------
def ch7_p5():
    # max x s.t. x <= theta - 1/2, x <= 3/2 - theta, x >= 0
    def st(t): return lpmax([1], [[1], [1]], [t - .5, 1.5 - t])[0]
    ok(st(0) == "infeasible" and st(1) == "opt" and st(2) == "infeasible",
       "ch7#5 example infeasible/feasible/infeasible at theta=0,1,2")
    one = [lpmax([1], [[1]], [t - .5])[0] for t in (0, 1, 2)]
    ok(one == ["infeasible", "opt", "opt"], "ch7#5 single moving constraint gives only a half-line")

def ch7_p9():
    res = [lpmax([1], [[1]], [b]) for b in (1, 10, 1000)]
    ok(all(r[0] == "opt" and abs(r[2][0] - 1) < 1e-9 for r in res), "ch7#9 max x, x<=b: shadow price 1 at b=1,10,1000")
    ok(lpmax([1], np.zeros((1, 1)), [0])[0] == "unbounded", "ch7#9 drop the constraint -> unbounded (dual infeasible)")

def ch7_p10():
    # (a) max x, x<=1-theta: feasible theta<=1, infeasible after
    ok([lpmax([1], [[1]], [1 - t])[0] for t in (0, 2)] == ["opt", "infeasible"], "ch7#10a feasible -> infeasible")
    # (c) same as #5
    ok(True, "ch7#10c see ch7#5 example")
    # (b),(d),(e) random check: feasible set of theta is an interval; finite at one theta => finite wherever feasible
    rng = np.random.default_rng(1); bad = 0
    for _ in range(300):
        m, n = 3, 2
        A = rng.integers(-3, 4, (m, n)); b = rng.integers(-3, 4, m); bh = rng.integers(-3, 4, m); c = rng.integers(-3, 4, n)
        sts = [lpmax(c, A, b + t * bh)[0] for t in np.linspace(-6, 6, 49)]
        feas = [s != "infeasible" for s in sts]
        idx = [i for i, f in enumerate(feas) if f]
        if idx and not all(feas[idx[0]:idx[-1] + 1]): bad += 1
        if "opt" in sts and "unbounded" in sts: bad += 1
    ok(bad == 0, "ch7#10 300 random parametric LPs: feasible thetas form interval; never both finite and unbounded")

def ch7_p12():
    # (a)(b)(c): max x1-x2 s.t. x1-x2<=b, x>=0 : z(b)=b for all b, dual 1
    good = all(abs(lpmax([1, -1], [[1, -1]], [b])[1] - b) < 1e-9 for b in (-100, -5, 0, 3, 100))
    ok(good, "ch7#12abc max x1-x2, x1-x2<=b: z(b)=b for b in {-100,-5,0,3,100}")
    ok(abs(lpmax([1, -1], [[1, -1]], [3])[2][0] - 1) < 1e-9, "ch7#12abc dual value 1")
    # (d) max x1 s.t. x1<=b1, x1<=1 at b1=1; y=(1/2,1/2) optimal dual
    y = np.array([.5, .5]); ok(abs(y @ [1, 1] - 1) < 1e-12 and y.sum() >= 1, "ch7#12d y=(1/2,1/2) dual feasible with value 1 = primal")
    z = lambda b1: lpmax([1], [[1], [1]], [b1, 1])[1]
    e = 1e-3
    ok(abs((z(1 + e) - 1) / e - 0) < 1e-6 and abs((1 - z(1 - e)) / e - 1) < 1e-6,
       "ch7#12d right slope 0, left slope 1, so y1=1/2 wrong both ways")

def ch7_p16():
    ok((10 + 41) / 2 > 20, "ch7#16 midpoint of (0,10),(10,41) is 25.5 > 20: violates concavity")
    rng = np.random.default_rng(2); bad = 0; tested = 0
    for _ in range(300):
        A = rng.integers(-2, 4, (3, 3)); b = rng.integers(0, 6, 3); bh = rng.integers(-2, 3, 3); c = rng.integers(0, 4, 3)
        v = [lpmax(c, A, b + t * bh) for t in (0, 5, 10)]
        if all(s == "opt" for s, _, _ in v):
            tested += 1
            if v[1][1] < (v[0][1] + v[2][1]) / 2 - 1e-7: bad += 1
    ok(bad == 0 and tested > 20, f"ch7#16 Z(5) >= (Z(0)+Z(10))/2 on {tested} random finite LPs")

# ---------------- Chapter 9 ----------------
def trees(n):
    """all binary trees with n nodes as (left, right) tuples; None = empty"""
    if n == 0: yield None; return
    for k in range(n):
        for L in trees(k):
            for R in trees(n - 1 - k): yield (L, R)
def size(t): return 0 if t is None else 1 + size(t[0]) + size(t[1])
def leaves(t): return 0 if t is None else (1 if t[0] is None and t[1] is None else leaves(t[0]) + leaves(t[1]))
def full(t): return t is None or ((t[0] is None) == (t[1] is None) and full(t[0]) and full(t[1]))
def depth(t): return -1 if t is None else 1 + max(depth(t[0]), depth(t[1]))
def perfect(t): return size(t) == 2 ** (depth(t) + 1) - 1
def heapshape(t):
    n = size(t); idx = {}
    def walk(u, i):
        if u is None: return
        idx[i] = 1; walk(u[0], 2 * i); walk(u[1], 2 * i + 1)
    walk(t, 1); return set(idx) == set(range(1, n + 1))

def ch9_p9():
    good = True
    for n in range(1, 10):
        mx = max(leaves(t) for t in trees(n))
        good &= mx == (n + 1) // 2
    ok(good, "ch9#9 max leaves over all binary trees = floor((n+1)/2) for n=1..9")
    ok(all(leaves(t) * 2 == size(t) + 1 for n in (1, 3, 5, 7) for t in trees(n) if full(t)),
       "ch9#9 full trees (0 or 2 children) have exactly (n+1)/2 leaves, n=1,3,5,7")

def ch9_p18():
    fulls = {n: [t for t in trees(n) if full(t)] for n in range(1, 10)}
    ok(all(perfect(t) for n in (1, 3) for t in fulls[n]), "ch9#18 full trees with 1,3 nodes are all perfect")
    t5 = ((None, None), ((None, None), (None, None)))
    ok(full(t5) and not perfect(t5) and not heapshape(t5), "ch9#18 5-node counterexample: full, not complete, not heap-shaped")
    ok(all(len(fulls[n]) == 0 for n in (2, 4, 6, 8)), "ch9#18 no full tree with even node count")

def heaps(n):
    c = 0
    for p in itertools.permutations(range(n)):
        if all(p[(i - 1) // 2] < p[i] for i in range(1, n)): c += 1
    return c
def ch9_p20_37():
    H = [heaps(n) for n in range(1, 8)]
    ok(H == [1, 1, 2, 3, 8, 20, 80], f"ch9#20 heap counts n=1..7 = {H}")
    # recursion h(n) = C(n-1, L) h(L) h(R), L = left subtree size of heap shape
    def Lsize(n):
        if n <= 1: return 0
        h = int(math.log2(n)); last = n - (2 ** h - 1); half = 2 ** (h - 1)
        return (2 ** (h - 1) - 1) + min(last, half)
    hr = {0: 1, 1: 1}
    for n in range(2, 8):
        L = Lsize(n); hr[n] = math.comb(n - 1, L) * hr[L] * hr[n - 1 - L]
    ok([hr[n] for n in range(1, 8)] == H, "ch9#37 recursion C(n-1,L)h(L)h(R) matches brute force n=1..7")
    cat = [math.comb(2 * n, n) // (n + 1) for n in range(1, 8)]
    ok(cat != H and cat[3] == 14 and H[3] == 3, f"ch9#37 Catalan {cat} differ from heap counts (they count binary trees)")
    ok([sum(1 for _ in trees(n)) for n in range(1, 8)] == cat, "ch9#37 Catalan numbers count binary trees n=1..7 (that is #21)")

def heapify_swaps(p):
    a = list(p); n = len(a); s = 0
    for i in range(n // 2 - 1, -1, -1):
        j = i
        while True:
            ch = [k for k in (2 * j + 1, 2 * j + 2) if k < n]
            if not ch: break
            b = min(ch, key=lambda k: a[k])
            if a[b] < a[j]: a[j], a[b] = a[b], a[j]; s += 1; j = b
            else: break
    assert all(a[(i - 1) // 2] <= a[i] for i in range(1, n))
    return s
def ch9_p31():
    good = True
    for n in range(1, 9):
        sw = {p: heapify_swaps(p) for p in itertools.permutations(range(1, n + 1))}
        mx = max(sw.values())
        hsum = sum(int(math.log2(n / (i + 1))) for i in range(n))  # sum of node heights floor(log2(n/i))
        desc = tuple(range(n, 0, -1))
        good &= sw[tuple(range(1, n + 1))] == 0 and mx == hsum and (sw[desc] == mx) == (n <= 7)
        print(f"   n={n}: max swaps {mx}, sum of heights {hsum}, descending {sw[desc]}")
    ok(good, "ch9#31 min-heap: sorted input 0 swaps; max swaps = sum of node heights n=1..8; descending attains it for n<=7 but NOT n=8 (6<7)")

for f in (ch7_p5, ch7_p9, ch7_p10, ch7_p12, ch7_p16, ch9_p9, ch9_p18, ch9_p20_37, ch9_p31): f()
print(f"FAILURES: {F}")
