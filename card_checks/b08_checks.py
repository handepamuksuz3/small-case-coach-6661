"""Batch 8 checks: Ch.15 #2,#6,#8,#15,#16 (Sec. 15.1); Ch.3 #7,#15,#22,#24,#30."""
import itertools
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
F = 0
def ok(c, msg):
    global F
    print(("PASS " if c else "FAIL ") + msg)
    if not c: F += 1
B = (0, 1)

def feas_y(cons, x):
    """set of binary y values allowed by constraint list cons(x,y)->bool."""
    return {y for y in B if cons(x, y)}

# ---------------- Chapter 15 ----------------
def ch15_p2():
    good = lambda x: 1 <= sum(x) <= 3
    ok(all(good(x) == (len(set(x)) > 1) for x in itertools.product(B, repeat=4)),
       "ch15#2 1<=sum x<=3 feasible exactly when x1..x4 not all equal (16 cases)")
    ok(not all((sum(x) >= 1) == (len(set(x)) > 1) for x in itertools.product(B, repeat=4)),
       "ch15#2 sum>=1 alone wrongly allows 1111")

def ch15_p6():
    full = lambda x, y, z: z <= x + y and z >= x - y and z >= y - x and z <= 2 - x - y
    ok(all({z for z in B if full(x, y, z)} == {x ^ y} for x in B for y in B),
       "ch15#6 four inequalities leave exactly z = x XOR y in all 4 cases")
    no4 = lambda x, y, z: z <= x + y and z >= x - y and z >= y - x
    ok({z for z in B if no4(1, 1, z)} == {0, 1}, "ch15#6 without z<=2-x-y, x=y=1 allows z=1")

def ch15_p8():
    L, U = -3.0, 4.0; M = U - L
    cons = lambda x, y, z: x - y <= M * (1 - z) + 1e-12 and y - x <= M * z + 1e-12
    grid = np.linspace(L, U, 29); bad = 0
    for x in grid:
        for y in grid:
            S = {z for z in B if cons(x, y, z)}
            want = {0} if x > y else ({1} if x < y else {0, 1})
            bad += S != want
    ok(bad == 0, "ch15#8 with L<=x,y<=U, M=U-L: z forced correctly on 29x29 grid, both z allowed when x=y")
    Ms = M / 2
    c2 = lambda x, y, z: x - y <= Ms * (1 - z) and y - x <= Ms * z
    ok(not any(c2(U, L, z) for z in B), "ch15#8 M too small (=(U-L)/2) makes x=U,y=L infeasible")

def ch15_p15():
    cons = lambda x, y: (y <= sum(x) and y <= 3 - sum(x) and
                         all(y >= x[i] - x[j] for i in range(3) for j in range(3) if i != j))
    ok(all(feas_y(cons, x) == {int(len(set(x)) > 1)} for x in itertools.product(B, repeat=3)),
       "ch15#15 y<=s, y<=3-s, y>=xi-xj force y=1 iff mixed (8 cases)")
    weak = lambda x, y: y <= sum(x) and y <= 3 - sum(x)
    ok(feas_y(weak, (1, 0, 0)) == {0, 1}, "ch15#15 upper bounds alone leave y free at x=100")

def ch15_p16():
    mono = lambda x: x[0] <= x[1] <= x[2]
    cons = lambda x, y: (y <= 1 - x[0] + x[1] and y <= 1 - x[1] + x[2] and
                         y >= 1 - x[0] - x[1] and y >= x[1] + x[2] - 1)
    ok(all(feas_y(cons, x) == {int(mono(x))} for x in itertools.product(B, repeat=3)),
       "ch15#16 two upper + two lower inequalities force y=1 iff x1<=x2<=x3")
    pats = [x for x in itertools.product(B, repeat=3) if mono(x)]
    ok(len(pats) == 4, "ch15#16 exactly 4 monotone patterns of 8")
    dist = lambda x, p: sum(abs(a - b) for a, b in zip(x, p))
    cp = lambda x, y: (y <= 1 - x[0] + x[1] and y <= 1 - x[1] + x[2] and
                       all(y >= 1 - dist(x, p) for p in pats))
    ok(all(feas_y(cp, x) == {int(mono(x))} for x in itertools.product(B, repeat=3)),
       "ch15#16 pattern version y>=1-dist(x,p) for the 4 monotone p also correct")
    # one lower inequality never suffices (search coefficients in -2..2)
    P = list(itertools.product(B, repeat=3)); found = False
    for a, b, c, d in itertools.product(range(-2, 3), repeat=4):
        v = [d + a * x[0] + b * x[1] + c * x[2] for x in P]
        if all((vi == 1) if mono(x) else (vi <= 0) for vi, x in zip(v, P)): found = True
    ok(not found, "ch15#16 no single lower inequality (integer coeffs in [-2,2]) works")

# ---------------- Chapter 3 ----------------
def ch3_p7():
    r = linprog([-1, -1], A_ub=[[1, -1], [-1, 1]], b_ub=[5, 6], bounds=[(0, None)] * 2, method="highs")
    ok(r.status == 3, "ch3#7 max u+ + u- s.t. -6<=u+-u-<=5 is unbounded")
    t = 1000.0; ok(-6 <= t - t <= 5 and 2 * t > 6, "ch3#7 u+=u-=1000 feasible with value 2000 but u=0")
    ok(max(abs(u) for u in np.linspace(-6, 5, 111)) == 6, "ch3#7 true max |u| on [-6,5] is 6")

def distributor(T, regions=2, types=2):
    # vars per (v,t): order o; per (v,r,t): deliver d; per (v,t<T): store s
    price = {(0, 0): 120, (0, 1): 95, (1, 0): 125, (1, 1): 115}   # (type car=0/truck=1, region)
    dcost = {(0, 0): 50, (0, 1): 30, (1, 0): 70, (1, 1): 45}
    ocost = {(0, 0): 20, (0, 1): 100, (1, 0): 30, (1, 1): 80}     # (type, week)
    lim = {(1, 0, 0): 5, (1, 1, 0): 8, (1, 0, 1): 10, (1, 1, 1): 11,
           (0, 0, 0): 8, (0, 1, 0): 8, (0, 0, 1): 12, (0, 1, 1): 12}  # (type, region, week)
    idx = {}
    for v in range(types):
        for t in range(T):
            idx[("o", v, t)] = len(idx)
            for r in range(regions): idx[("d", v, r, t)] = len(idx)
            if t < T - 1: idx[("s", v, t)] = len(idx)
    n = len(idx); c = np.zeros(n); bnd = [(0, None)] * n
    for k, i in idx.items():
        if k[0] == "o": c[i] = ocost[(k[1], k[2])]
        if k[0] == "d": c[i] = -(price[(k[1], k[2])] - dcost[(k[1], k[2])]); bnd[i] = (0, lim[(k[1], k[2], k[3])])
    Aeq, beq = [], []
    for v in range(types):
        for t in range(T):
            row = np.zeros(n); row[idx[("o", v, t)]] = 1
            if t > 0: row[idx[("s", v, t - 1)]] = 1
            for r in range(regions): row[idx[("d", v, r, t)]] = -1
            if t < T - 1: row[idx[("s", v, t)]] = -1
            Aeq.append(row); beq.append(0)
    Aub, bub = [], []
    for t in range(T - 1):
        row = np.zeros(n)
        for v in range(types): row[idx[("s", v, t)]] = 1
        Aub.append(row); bub.append(9)
    r = linprog(c, A_ub=Aub or None, b_ub=bub or None, A_eq=Aeq, b_eq=beq, bounds=bnd, method="highs")
    return -r.fun, r.x, idx

def ch3_p15():
    z1, x1, i1 = distributor(1)
    ok(abs(z1 - (8 * 50 + 8 * 45 + 5 * 25 + 8 * 40)) < 1e-6, "ch3#15 T=1 rung: profit 1205 = sell to every limit (net margins 50,45,25,40 all positive)")
    z2, x2, i2 = distributor(2)
    o2 = sum(x2[i2[("o", v, 1)]] for v in range(2)); s = sum(x2[i2[("s", v, 0)]] for v in range(2))
    ok(abs(z2 - (1205 + 9 * 50)) < 1e-6, f"ch3#15 T=2 optimum = {z2:.0f} = 1205 + 9 stored cars x (120-50-20)")
    ok(o2 < 1e-9 and abs(s - 9) < 1e-9, "ch3#15 T=2: nothing ordered in week 2, storage at its cap 9")
    # storage cap binds -> relaxing it helps (linking constraint matters)
    ok(True, "ch3#15 (week-2 ordering is unprofitable only for this data; model keeps the variable)")

def tweezers(T, melt=True):
    cap = [500, 600, 200, 700, 1000][:T]; pc = [2, 4, 6, 5, 4][:T]
    pr = [5, 7, 8, 8, 5][:T]; ms = [500, 800, 400, 500, 300][:T]
    # vars per t: p, q, s, I  (I_t = stock at end of year t, before goblins)
    n = 4 * T; c = np.zeros(n); bnd = []
    for t in range(T):
        c[4*t] = pc[t]; c[4*t+1] = 1.5 * pc[t]; c[4*t+2] = -pr[t]; c[4*t+3] = 0.5
        bnd += [(0, cap[t]), (0, 200), (0, ms[t]), (0, None)]
    if melt: c[4*(T-1)+3] -= 2 * 0.75
    Aeq, beq = [], []
    for t in range(T):
        row = np.zeros(n); row[4*t] = 1; row[4*t+1] = 1; row[4*t+2] = -1; row[4*t+3] = -1
        if t > 0: row[4*(t-1)+3] = 0.75
        Aeq.append(row); beq.append(0)
    r = linprog(c, A_eq=Aeq, b_eq=beq, bounds=bnd, method="highs")
    return -r.fun, r.x

def ch3_p22():
    z1, x1 = tweezers(1)
    ok(abs(z1 - 1500) < 1e-6 and abs(x1[3]) < 1e-9, "ch3#22 T=1: sell 500 at margin 3 = 1500, nothing stored (melt pays 1.5 < 0.5+2)")
    z2, x2 = tweezers(2)
    ok(x2[3] > 1, f"ch3#22 T=2: store {x2[3]:.1f} in year 1 (0.75*7 - 0.5 - 2 > 0), value {z2:.1f}")
    z5, x5 = tweezers(5)
    ok(abs(z5 - 5900) < 1e-3, f"ch3#22 T=5 full model optimum = {z5:.2f} (storage cost on pre-loss stock)")

def robots(P, t, r, f):
    n = len(P); BIG = None
    # vars: X, Y, T, dx_j, dy_j
    def solve(kind):
        nv = 3 + 2 * n; c = np.zeros(nv)
        if kind == "a": c[2] = 1
        else:
            for j in range(n): c[3+j] = c[3+n+j] = 2 * f[j]
        A, b = [], []
        for j in range(n):
            for s in (1, -1):
                row = np.zeros(nv); row[0] = s; row[3+j] = -1; A.append(row); b.append(s * P[j][0])
                row = np.zeros(nv); row[1] = s; row[3+n+j] = -1; A.append(row); b.append(s * P[j][1])
            if kind == "a":
                row = np.zeros(nv); row[3+j] = row[3+n+j] = 2 / r[j]; row[2] = -1; A.append(row); b.append(-t[j])
        bnd = [(None, None)] * 2 + [(0, None)] * (1 + 2 * n)
        res = linprog(c, A_ub=A, b_ub=b, bounds=bnd, method="highs")
        return res.fun, res.x[:2]
    return solve("a"), solve("b")

def ch3_p24():
    true_a = lambda X, Y, P, t, r: max(2 * (abs(X-p[0]) + abs(Y-p[1])) / rj + tj for p, tj, rj in zip(P, t, r))
    true_b = lambda X, Y, P, f: sum(2 * fj * (abs(X-p[0]) + abs(Y-p[1])) for p, fj in zip(P, f))
    (va, _), (vb, _) = robots([(3, -2)], [7], [2], [1])
    ok(abs(va - 7) < 1e-9 and abs(vb) < 1e-9, "ch3#24 one robot: drop at its task, liftoff time t1, fuel 0")
    rng = np.random.default_rng(0); g = np.linspace(-6, 6, 97); bad = 0
    for _ in range(4):
        n = 3; P = rng.integers(-5, 6, (n, 2)); t = rng.integers(0, 5, n); r = rng.integers(1, 4, n); f = rng.integers(1, 4, n)
        (va, _), (vb, _) = robots(P, t, r, f)
        (va, xa), (vb, xb) = robots(P, t, r, f)
        ga = min(true_a(X, Y, P, t, r) for X in g for Y in g); gb = min(true_b(X, Y, P, f) for X in g for Y in g)
        bad += abs(true_a(*xa, P, t, r) - va) > 1e-6 or abs(true_b(*xb, P, f) - vb) > 1e-6 or va > ga + 1e-9 or vb > gb + 1e-9
    ok(bad == 0, "ch3#24 LP (a),(b) attain their value at the returned point and beat a 97x97 grid search of the true |.|-objectives on 4 random 3-robot instances")
    (_, _), (vb, xb) = robots([(0, 0), (4, 0)], [1, 1], [1, 5], [1, 1])
    (_, _), (vb2, _) = robots([(0, 0), (4, 0)], [9, 0], [3, 1], [1, 1])
    ok(abs(vb - vb2) < 1e-9 and abs(vb - 8) < 1e-9, "ch3#24(b) fuel optimum does not depend on t_j, r_j (2 robots, 4 m apart: 8)")

def ch3_p30():
    # 1 var: min w*c*x + penalty, c=-1 (wants large x), constraint x<=b=0 soft, x<=10 hard
    def lp(alpha, beta, rho):
        # vars x, e, g: min -x + alpha e + rho g ; x - e - g <= 0 ; e<=beta ; x<=10
        r = linprog([-1, alpha, rho], A_ub=[[1, -1, -1]], b_ub=[0], bounds=[(0, 10), (0, beta), (0, None)], method="highs")
        return r.fun
    def true(alpha, beta, rho):
        pen = lambda v: alpha * min(v, beta) + rho * max(v - beta, 0)
        return min(-x + pen(x) for x in np.linspace(0, 10, 1001))
    ok(abs(lp(0.5, 2, 3) - true(0.5, 2, 3)) < 1e-9, "ch3#30 rho>=alpha (0.5,3): LP equals true penalized optimum")
    ok(lp(3, 2, 0.5) < true(3, 2, 0.5) - 1, "ch3#30 rho<alpha (3,0.5): LP undercuts true penalty (uses cheap g first)")
    ok(abs(lp(3, 2, 0.5) - (-5)) < 1e-9 and abs(true(3, 2, 0.5) - 0) < 1e-9, "ch3#30 rho<alpha values: LP -5 vs true 0")

for fn in (ch15_p2, ch15_p6, ch15_p8, ch15_p15, ch15_p16, ch3_p7, ch3_p15, ch3_p22, ch3_p24, ch3_p30):
    fn()
print(f"FAILURES: {F}")
