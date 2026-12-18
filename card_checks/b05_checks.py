"""Verification for batch 5 ladder cards: Ch. 13 #8, #10, #13, #16, #20, #22.
Run: python3 -I b05_checks.py   (needs numpy, scipy)"""
import itertools
from collections import deque
from math import comb, factorial
import numpy as np
from scipy.optimize import linprog


def ok(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond:
        ok.fails += 1
ok.fails = 0


# ---------------------------------------------------------------- helpers
def max_flow(cap, s, t):
    """Edmonds-Karp (BFS augmenting paths). cap: dict {(u,v): capacity}.
    Returns (value, flow dict on the original arcs)."""
    nodes = {u for a in cap for u in a} | {s, t}
    res = {}
    adj = {u: set() for u in nodes}
    for (u, v), c in cap.items():
        res[(u, v)] = res.get((u, v), 0) + c
        res.setdefault((v, u), 0)
        adj[u].add(v); adj[v].add(u)
    value = 0
    while True:
        par = {s: None}
        q = deque([s])
        while q and t not in par:
            u = q.popleft()
            for v in adj[u]:
                if v not in par and res[(u, v)] > 0:
                    par[v] = u; q.append(v)
        if t not in par:
            break
        path, v = [], t
        while par[v] is not None:
            path.append((par[v], v)); v = par[v]
        d = min(res[a] for a in path)
        for (u, v) in path:
            res[(u, v)] -= d; res[(v, u)] += d
        value += d
    # recover a flow on original arcs (net of antiparallel pairs)
    flow = {}
    for (u, v), c in cap.items():
        back = cap.get((v, u), 0)
        net = (c + back) - res[(u, v)] - back  # = c - res if no antiparallel arc
        flow[(u, v)] = max(0, min(c, net))
    return value, flow


def min_cut_value(cap, s, t):
    """Brute force over all s-t cuts."""
    nodes = sorted({u for a in cap for u in a} - {s, t}, key=str)
    best = None
    for r in range(len(nodes) + 1):
        for sub in itertools.combinations(nodes, r):
            S = {s, *sub}
            val = sum(c for (u, v), c in cap.items() if u in S and v not in S)
            best = val if best is None else min(best, val)
    return best


def flow_value(flow, s):
    return sum(f for (u, v), f in flow.items() if u == s) - sum(f for (u, v), f in flow.items() if v == s)


def is_feasible_flow(cap, flow, s, t):
    if any(not (0 <= flow[a] <= cap[a]) for a in cap):
        return False
    nodes = {u for a in cap for u in a} - {s, t}
    for w in nodes:
        if sum(f for (u, v), f in flow.items() if v == w) != sum(f for (u, v), f in flow.items() if u == w):
            return False
    return True


# ---- grids for Koenig-Egervary
def ke_indep_by_flow(cells):
    """Max independent set of Xs via the book's network (proof of Thm 13.4.4)."""
    INF = 10 ** 6
    cap = {}
    for (i, j) in cells:
        cap[('s', ('R', i))] = 1
        cap[(('C', j), 't')] = 1
        cap[(('R', i), ('C', j))] = INF
    return max_flow(cap, 's', 't')[0] if cells else 0


def ke_min_cover(cells):
    rows = sorted({i for i, _ in cells}); cols = sorted({j for _, j in cells})
    lines = [('r', i) for i in rows] + [('c', j) for j in cols]
    for k in range(len(lines) + 1):
        for L in itertools.combinations(lines, k):
            R = {i for t, i in L if t == 'r'}; C = {j for t, j in L if t == 'c'}
            if all(i in R or j in C for (i, j) in cells):
                return k


def shape_T(w, h):  # top bar of width w, stem in middle column, total height h
    m = (w + 1) // 2
    return {(1, j) for j in range(1, w + 1)} | {(i, m) for i in range(1, h + 1)}


def shape_Pi(w, h):  # top bar of width w, legs in columns 1 and w, height h
    return {(1, j) for j in range(1, w + 1)} | {(i, 1) for i in range(1, h + 1)} | {(i, w) for i in range(1, h + 1)}


def shape_Exists(w, h):  # three bars (rows 1, middle, h) of width w, spine in column w
    mid = (h + 1) // 2
    return {(r, j) for r in (1, mid, h) for j in range(1, w + 1)} | {(i, w) for i in range(1, h + 1)}


# ---- posets
def antichain_stats(elems, comparable):
    """Exhaustive branch-and-bound: (max antichain size, number of max antichains, list of them)."""
    N = len(elems)
    comp = [0] * N
    for a in range(N):
        for b in range(N):
            if a != b and comparable(elems[a], elems[b]):
                comp[a] |= 1 << b
    best = [0, 0, []]

    def rec(i, allowed, chosen):
        # allowed: bitmask of indices >= i still compatible
        rem = bin(allowed >> i).count('1')
        if len(chosen) + rem < best[0]:
            return
        if i == N:
            if len(chosen) > best[0]:
                best[0], best[1], best[2] = len(chosen), 1, [list(chosen)]
            elif len(chosen) == best[0]:
                best[1] += 1; best[2].append(list(chosen))
            return
        if (allowed >> i) & 1:
            chosen.append(i)
            rec(i + 1, allowed & ~comp[i], chosen)
            chosen.pop()
        rec(i + 1, allowed & ~(1 << i), chosen)
    rec(0, (1 << N) - 1, [])
    return best[0], best[1], [[elems[i] for i in A] for A in best[2]]


def subset_comparable(a, b):
    return (a & b) == a or (a & b) == b


def set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def random_poset(n, rng, p):
    """Return ge[i][j] = True iff i >= j, from a random DAG (edges i->j for i<j) + transitive closure."""
    ge = [[i == j for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                ge[j][i] = True  # j >= i
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if ge[i][k] and ge[k][j]:
                    ge[i][j] = True
    return ge


def is_chain(S, ge):
    return all(ge[a][b] or ge[b][a] for a, b in itertools.combinations(S, 2))


def longest_chain_in(S, ge):
    S = list(S)
    best = 0
    for r in range(len(S), 0, -1):
        for C in itertools.combinations(S, r):
            if is_chain(C, ge):
                return r
    return best


def gk_max_kfamily(ge, k):
    n = len(ge)
    for r in range(n, -1, -1):
        for W in itertools.combinations(range(n), r):
            if longest_chain_in(W, ge) <= k:
                return r


def gk_partitions(ge):
    n = len(ge)
    return [p for p in set_partitions(list(range(n))) if all(is_chain(B, ge) for B in p)]


def gk_min_cover(ge, k, parts=None):
    parts = parts or gk_partitions(ge)
    return min(sum(min(len(B), k) for B in p) for p in parts)


def gk_lp(ge, k):
    n = len(ge)
    chains = [C for r in range(1, n + 1) for C in itertools.combinations(range(n), r) if is_chain(C, ge)]
    A = np.zeros((len(chains), n))
    for r, C in enumerate(chains):
        A[r, list(C)] = 1
    res = linprog(-np.ones(n), A_ub=A, b_ub=k * np.ones(len(chains)), bounds=[(0, 1)] * n, method='highs')
    return -res.fun


# ---------------------------------------------------------------- problems
def p8():
    # (a) KE theorem itself on every 0/1 pattern in a 3x3 grid
    good = True
    for bits in range(512):
        cells = {(i // 3 + 1, i % 3 + 1) for i in range(9) if bits >> i & 1}
        good &= ke_indep_by_flow(cells) == ke_min_cover(cells)
    ok(good, "13.8: max independent Xs (max flow on book's network) = min line cover for all 512 patterns in a 3x3 grid")
    T = shape_T(3, 3)
    ok(ke_indep_by_flow(T) == 2 and ke_min_cover(T) == 2, "13.8: T drawn 3 wide x 3 tall: max independent = 2 = min cover (so 1 line fails)")
    ok(all(ke_indep_by_flow(shape_T(w, h)) >= 2 for w in range(2, 7) for h in range(2, 7)),
       "13.8: T with bar width 2..6, height 2..6 always has 2 independent Xs")
    P = shape_Pi(3, 3)
    ok(ke_indep_by_flow(P) == 3 and ke_min_cover(P) == 3, "13.8: Pi drawn 3x3: max independent = 3 = min cover (2 lines fail)")
    ok(all(ke_min_cover(shape_Pi(w, 2)) == 2 for w in range(3, 7)),
       "13.8: Pi with legs only 1 cell below the bar (height 2) CAN be covered by 2 lines (rows 1, 2)")
    ok(ke_min_cover(shape_Pi(2, 4)) == 2, "13.8: Pi only 2 wide CAN be covered by 2 lines (its 2 columns)")
    ok(all(ke_indep_by_flow(shape_Pi(w, h)) == 3 for w in range(3, 7) for h in range(3, 7)),
       "13.8: Pi with width>=3 and height>=3 (w,h<=6): max independent = 3")
    E = shape_Exists(4, 5)
    ok(ke_indep_by_flow(E) == 4 and ke_min_cover(E) == 4, "13.8: reversed E drawn 4 wide x 5 tall: max independent = 4 = min cover")
    ok(ke_min_cover(shape_Exists(3, 5)) == 3, "13.8: reversed E only 3 wide CAN be covered by 3 lines (its 3 columns)")
    ok(ke_min_cover(shape_Exists(4, 3)) == 3, "13.8: reversed E only 3 tall (bars touch) CAN be covered by 3 lines (its rows)")
    ok(all(ke_indep_by_flow(shape_Exists(w, h)) == 4 for w in range(4, 7) for h in (5, 7)),
       "13.8: reversed E with width>=4 and height 5 or 7: max independent = 4")


def p10():
    cap = {('s', 'a'): 10, ('a', 'b'): 10, ('b', 'a'): 2, ('b', 't'): 10}
    f = {('s', 'a'): 8, ('a', 'b'): 10, ('b', 'a'): 2, ('b', 't'): 8}
    S = {'s', 'a'}
    ok(is_feasible_flow(cap, f, 's', 't') and flow_value(f, 's') == 8,
       "13.10: 4-node example s->a->b->t with back arc b->a: f feasible, value 8")
    ok(max_flow(cap, 's', 't')[0] == 10 and min_cut_value(cap, 's', 't') == 10,
       "13.10: same network: Edmonds-Karp max flow = 10 = brute-force min cut")
    fwd = [(u, v) for (u, v) in cap if u in S and v not in S]
    bwd = [(u, v) for (u, v) in cap if v in S and u not in S]
    ok(sum(cap[a] for a in fwd) == 10 and all(f[a] == cap[a] for a in fwd) and sum(f[a] for a in bwd) == 2,
       "13.10: cut S={s,a}: value 10, every S->T arc saturated, backward arc b->a carries 2")
    cap2 = {('s', 't'): 10, ('t', 's'): 2}
    f2 = {('s', 't'): 10, ('t', 's'): 2}
    ok(is_feasible_flow(cap2, f2, 's', 't') and flow_value(f2, 's') == 8 and max_flow(cap2, 's', 't')[0] == 10,
       "13.10: 2-node version (arcs s->t cap 10, t->s cap 2) also works: value 8, max 10")
    # identity: value = (flow S->T) - (flow T->S) for every cut, on random graphs and EK flows
    rng = np.random.default_rng(10)
    good = True
    for _ in range(200):
        n = int(rng.integers(3, 7))
        V = ['s', 't'] + list(range(n - 2))
        capr = {(u, v): int(rng.integers(1, 6)) for u in V for v in V if u != v and rng.random() < .5}
        if not capr:
            continue
        val, fl = max_flow(capr, 's', 't')
        good &= is_feasible_flow(capr, fl, 's', 't') and flow_value(fl, 's') == val
        good &= val == min_cut_value(capr, 's', 't')
        inner = [x for x in V if x not in ('s', 't')]
        for r in range(len(inner) + 1):
            for sub in itertools.combinations(inner, r):
                SS = {'s', *sub}
                fw = sum(x for (u, v), x in fl.items() if u in SS and v not in SS)
                bw = sum(x for (u, v), x in fl.items() if v in SS and u not in SS)
                good &= (fw - bw == val)
    ok(good, "13.10: 200 random graphs: EK flow feasible, max flow = min cut, and value = forward - backward flow across EVERY cut")


def p13():
    n = 4
    U = range(1 << n)
    refl = all(subset_comparable(a, a) and (a & a) == a for a in U)
    anti = all(not ((a & b) == b and (b & a) == a) or a == b for a in U for b in U)  # a>=b and b>=a => a==b
    trans = all(not ((a & b) == b and (b & c) == c) or (a & c) == c for a in U for b in U for c in U)
    ok(refl and anti and trans, "13.13: superset relation on the 16 subsets of {1,2,3,4} is reflexive, antisymmetric, transitive")
    size, count, maxes = antichain_stats(list(U), subset_comparable)
    ok(size == 6 and count == 1 and sorted(maxes[0]) == sorted(a for a in U if bin(a).count('1') == 2),
       "13.13: exhaustive search: largest antichain has 6 sets, and the 2-element subsets are the ONLY one")
    b = lambda s: sum(1 << (int(c) - 1) for c in s)
    chains = [['', '1', '12', '123', '1234'], ['2', '23', '234'], ['3', '13', '134'], ['4', '14', '124'], ['24'], ['34']]
    cm = [[b(s) for s in C] for C in chains]
    part = sorted(x for C in cm for x in C) == list(U)
    ischain = all((C[i] & C[i + 1]) == C[i] for C in cm for i in range(len(C) - 1))
    ok(len(chains) == 6 and part and ischain, "13.13: explicit partition of the 16 subsets into 6 chains is valid")
    ok([factorial(k) * factorial(4 - k) for k in range(5)] == [24, 6, 4, 6, 24],
       "13.13: a k-set lies on k!(4-k)! of the 4! = 24 maximal chains: 24,6,4,6,24 (min 4 only at k=2)")


def p20():
    for n in range(0, 7):
        size, count, maxes = antichain_stats(list(range(1 << n)), subset_comparable)
        levels = {frozenset(a for a in range(1 << n) if bin(a).count('1') == k) for k in (n // 2, (n + 1) // 2)}
        found = {frozenset(A) for A in maxes}
        exp_count = 1 if n % 2 == 0 else 2
        ok(size == comb(n, n // 2) and count == exp_count and found == levels,
           f"13.20: n={n}: largest antichain size {size} = C(n,floor(n/2)); number of largest = {count}; they are exactly the middle level(s)")
    # Problem 18 is the n=3 case
    s3, c3, _ = antichain_stats(list(range(8)), subset_comparable)
    ok(s3 == 3 and c3 == 2, "13.18 (via 13.20): n=3 has exactly 2 maximum antichains of size 3")
    ok(all(min(factorial(k) * factorial(n - k) for k in range(n + 1)) == factorial(n // 2) * factorial(n - n // 2)
           and [k for k in range(n + 1) if factorial(k) * factorial(n - k) == factorial(n // 2) * factorial(n - n // 2)]
           == sorted({n // 2, (n + 1) // 2}) for n in range(1, 13)),
       "13.20: n=1..12: k!(n-k)! (maximal chains through a k-set) is minimized exactly at k = floor(n/2), ceil(n/2)")


def p16():
    rng = np.random.default_rng(16)
    good_gk, good_lp, good_cov = True, True, True
    tested = 0
    for _ in range(150):
        n = int(rng.integers(2, 7))
        ge = random_poset(n, rng, float(rng.choice([.2, .35, .5])))
        parts = gk_partitions(ge)
        for k in (1, 2, 3):
            a = gk_max_kfamily(ge, k)
            b = gk_min_cover(ge, k, parts)
            good_gk &= (a == b)
            good_lp &= abs(gk_lp(ge, k) - a) < 1e-7
            tested += 1
    ok(good_gk, f"13.16: Greene-Kleitman max |W| = min sum f^k(C) on {tested} (poset,k) cases, posets with 2..6 elements, k=1,2,3")
    ok(good_lp, "13.16: LP  max sum x_v s.t. sum_{v in C} x_v <= k (all chains C), 0<=x<=1  has optimum = max k-family on the same cases")
    # small rung: chain a<b<c plus isolated d (indices 0,1,2,3), k=2
    ge4 = [[i == j or (i > j and j < 3 and i < 3) for j in range(4)] for i in range(4)]
    ok(gk_max_kfamily(ge4, 2) == 3 and gk_min_cover(ge4, 2) == 3 and gk_max_kfamily(ge4, 1) == 2,
       "13.16: chain a<b<c plus isolated d: max 2-family = 3 = min cover cost (chain {a,b,c} costs min(3,2)=2, {d} costs 1); max antichain = 2")
    # trap: the optimal chain covering depends on k.  Poset: a<b<d<e, c<d, b<f
    # (indices a=0,b=1,c=2,d=3,e=4,f=5; ge[i][j] means i >= j)
    rel = [(1, 0), (3, 0), (3, 1), (3, 2), (4, 0), (4, 1), (4, 2), (4, 3), (5, 0), (5, 1)]
    n = 6
    ge = [[i == j or (i, j) in rel for j in range(n)] for i in range(n)]
    ok(all(ge[i][j] for i in range(n) for k in range(n) for j in range(n) if ge[i][k] and ge[k][j]),
       "13.16: example poset a<b<d<e, c<d, b<f is transitively closed")
    parts = gk_partitions(ge)
    opt = {k: [sorted(map(sorted, p)) for p in parts if sum(min(len(B), k) for B in p) == gk_min_cover(ge, k, parts)]
           for k in (1, 2, 3)}
    vals = [gk_max_kfamily(ge, k) for k in (1, 2, 3)]
    ok(vals == [2, 4, 5] and opt[1] == [[[0, 1, 5], [2, 3, 4]]] and opt[3] == [[[0, 1, 3, 4], [2], [5]]],
       "13.16: in that poset max k-family = 2,4,5 for k=1,2,3; unique optimal covering for k=1 is {a,b,f},{c,d,e}; for k=3 it is {a,b,d,e},{c},{f}")
    # exhaustive: every poset on <= 5 elements has ONE chain partition optimal for all k at once
    none_small = True
    for n in range(1, 6):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for mask in range(1 << len(pairs)):
            ge = [[i == j for j in range(n)] for i in range(n)]
            for t, (i, j) in enumerate(pairs):
                if mask >> t & 1:
                    ge[j][i] = True
            for k in range(n):
                for i in range(n):
                    for j in range(n):
                        if ge[i][k] and ge[k][j]:
                            ge[i][j] = True
            parts = gk_partitions(ge)
            ms = {k: min(sum(min(len(B), k) for B in p) for p in parts) for k in range(1, n + 1)}
            if not any(all(sum(min(len(B), k) for B in p) == ms[k] for k in ms) for p in parts):
                none_small = False
    ok(none_small, "13.16: exhaustive over all posets on <= 5 elements: some chain partition is optimal for every k at once (so 6 elements is the smallest such trap)")


def longest(seq, rel):
    best = [1] * len(seq)
    for j in range(len(seq)):
        for i in range(j):
            if rel(seq[i], seq[j]):
                best[j] = max(best[j], best[i] + 1)
    return max(best) if seq else 0


def p22():
    nondec = lambda a, b: a <= b
    noninc = lambda a, b: a >= b
    ok(longest([7], nondec) == 1 and longest([7], noninc) == 1,
       "13.22: alpha=beta=1, the 1-number sequence (7): no nondecreasing or nonincreasing subsequence of length 2 -> statement false as written")
    good = True
    for al in range(1, 5):
        for be in range(1, 5):
            seq = [(be - 1 - blk) * al + r for blk in range(be) for r in range(1, al + 1)]
            good &= len(seq) == al * be and longest(seq, nondec) == al and longest(seq, noninc) == be
    ok(good, "13.22: for all alpha,beta in 1..4, a sequence of alpha*beta numbers (beta increasing blocks of length alpha, blocks descending) has longest nondecr = alpha, nonincr = beta")
    good = True
    cases = [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 2), (2, 3), (3, 2)]
    for al, be in cases:
        L = al * be + 1
        for seq in itertools.product(range(L), repeat=L):
            if not (longest(seq, nondec) >= al + 1 or longest(seq, noninc) >= be + 1):
                good = False; break
    ok(good, "13.22: every sequence of alpha*beta+1 numbers (all value patterns incl. ties) has the property, (alpha,beta) in " + str(cases))
    # Dilworth link: order (i,x_i) >= (j,x_j) iff i>=j and x_i>=x_j; chains = nondecreasing subsequences,
    # min chain partition = longest strictly decreasing subsequence (antichain)
    rng = np.random.default_rng(22)
    good = True
    for _ in range(150):
        L = int(rng.integers(1, 8))
        seq = [int(v) for v in rng.integers(0, 4, size=L)]
        ge = [[(i >= j and seq[i] >= seq[j]) for j in range(L)] for i in range(L)]
        width = longest(seq, lambda a, b: a > b)
        minpart = min(len(p) for p in gk_partitions(ge))
        good &= (width == minpart)
    ok(good, "13.22: 150 random sequences: min # of nondecreasing subsequences covering it = longest strictly decreasing subsequence (Dilworth)")


if __name__ == '__main__':
    for f in [p8, p10, p13, p16, p20, p22]:
        f()
    print(f"FAILURES: {ok.fails}")
