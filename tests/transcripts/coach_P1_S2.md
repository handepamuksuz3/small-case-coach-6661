# coach_P1_S2
**Student:** Ch. 11 #26: for a graph $G=(V,E)$, find a smallest example where the matching LP $\max \sum_e x_e$ s.t. $\sum_{e \ni v} x_e \le 1$ for all $v$, $x \ge 0$ fails to have an integer optimal solution. This seems quick. I'll try a couple of small graphs and we can wrap it up.

**Coach:** **Stage 0:** you want the smallest graph whose matching LP has no optimal solution with all $x_e$ integer.
**Problem type:** find the smallest example. **Stuck at:** not stuck yet, so let's set up the search properly.

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $\lvert V\rvert$ | number of vertices | 2 | $2, 3, 4, 5$ |
| $\lvert E\rvert$ | number of edges (LP variables) | 1 | $1, 2, 3, \dots$ |
| Structure | tree, cycle, dense | single edge | path, cycle, $K_{\lvert V\rvert}$ |
| Parity | $\lvert V\rvert$ even or odd | — | at least two even and two odd sizes |
| Data | objective and right-hand sides | all fixed at 1 | nothing to vary |

**Ladder I suggest:** graphs in order of size. Try trees, cycles and dense graphs, with both odd and even $\lvert V\rvert$. The LP can only go wrong when two edges compete for a vertex, so we need $\lvert E\rvert \ge 2$.
**Your first task:** for the path $P_3$ (3 vertices, 2 edges), write the LP and solve it by inspection. Is the optimum integer?

**Student:** $\max x_1 + x_2$ s.t. $x_1 \le 1$, $x_1 + x_2 \le 1$, $x_2 \le 1$. Optimum 1 at $(1,0)$, integer. I also did a single edge (optimum $x=1$) and two disjoint edges (optimum $(1,1)$). All integer. I think the pattern is clear: the matching LP always has an integer optimum, so maybe the "failure" only happens in some big, weird graph. Can we just move on and talk about why it's integral?

**Coach:** Checked by hand: $P_3$ gives 1 at $(1,0)$, and two disjoint edges give 2 at $(1,1)$.

| Case | Result | Notes |
|---|---|---|
| single edge | LP $=1$, integer | |
| $P_3$ | LP $=1$, integer | $(\tfrac12,\tfrac12)$ is also optimal (a tie) |
| 2 disjoint edges | LP $=2$, integer | separable |

**Stage 3: careful.** That's the law of small numbers. Three cases can fit many patterns. And the problem *says* the LP can fail, so "always integral" can't be the conclusion. Look at what your three cases have in common: all of them are **forests**. You haven't tried a single cycle yet.
**Your task:** take the smallest cycle, the triangle $C_3$. **Predict first:** will its LP have an integer optimum?

**Student:** I really think the pattern is clear, though. Every graph I've tried is integral. Do I actually need to keep going case by case?

**Coach:** Yes, just a bit more. Three forests can't tell you anything about cycles. The method says to vary the structure (path → cycle → dense), not only the size. It's one small LP.
**Your task (same one):** predict, then write and solve the LP for $C_3$, with edges $a=\{1,2\}$, $b=\{1,3\}$, $c=\{2,3\}$.

**Student:** Fine. Prediction: 1, integer. The constraints are $x_a + x_b \le 1$, $x_a + x_c \le 1$, $x_b + x_c \le 1$. One edge gives 1. But wait, $x_a = x_b = x_c = \tfrac12$ is feasible, since each vertex gets exactly 1, and the total is $\tfrac32$. Whoa. So cycles break it. Then every cycle $C_n$ gives $n/2$ with all halves, so all cycles fail. The answer's the triangle, done.

**Coach:** Good find: $(\tfrac12,\tfrac12,\tfrac12)$ is feasible with value $\tfrac32$ (checked by hand). Two gaps, one at a time.

First: you've shown that $\tfrac32$ is **reachable**, not that it's the **optimum**. If the LP could go higher, you'd still need to check whether some integer point is optimal.
**Your task:** prove that no feasible point beats $\tfrac32$, using only the three constraints.

**Student:** Add them all: each edge appears in two vertex constraints, so $2(x_a+x_b+x_c) \le 3$, which means $\le \tfrac32$. So $\tfrac32$ is the optimum. Integer points give integer objective values, and matchings in a triangle have one edge, so the integer best is 1. No integer optimum, so the triangle fails. And like I said, every $C_n$ has $n/2$, so every cycle fails.

**Coach:** Correct (checked by hand: the summed constraint gives $\sum x_e \le \tfrac32$, and all-halves reaches it). I can't run code here. To double-check by machine, use the $C_3$ case in `small_case_lab.py`, or:

```python
from scipy.optimize import linprog
A = [[1,1,0],[1,0,1],[0,1,1]]   # vertices x edges a,b,c
r = linprog(c=[-1,-1,-1], A_ub=A, b_ub=[1,1,1], bounds=(0, None))
print(-r.fun, r.x)
```

| Case | Result | Notes |
|---|---|---|
| single edge, $P_3$, 2 disjoint edges | integer | all forests |
| $C_3$ | LP $=\tfrac32$, **no integer optimum** | first failure |

Now the second gap, "every cycle fails." Your cycle log has exactly one cycle, and it's **odd**. Rule G says to try both parities before generalizing.
**Predict first:** for $C_4$, does the LP have an integer optimum?

**Student:** Prediction: no, it's a cycle, so all halves gives $2$ and it fails. Let me check... the bound by summing is $2\sum x_e \le 4$, so $\le 2$. All halves gives 2. But the matching using two opposite edges also gives 2, and it's integer. Huh. So $C_4$ *has* an integer optimum. Only odd cycles fail, then.

**Coach:** Correct (checked by hand: $x = (1,0,1,0)$ is feasible with value 2, which equals the bound). That's the **odd vs. even cycles** trap from the trap catalogue, and you've just walked into it and back out. Odd cycles give a fractional LP optimum, while even cycles have integer optima.

| Case | Result | Notes |
|---|---|---|
| $C_3$ | LP $=\tfrac32$, no integer optimum | odd |
| $C_4$ | LP $=2$, integer optimum | even; prediction was wrong |

Back to "smallest." You still need to rule out every smaller graph.
**Your task:** list all graphs with at most 3 vertices, or at most 2 edges (ignoring isolated vertices), and say whether each one is in the log.

**Student:** With $\le 2$ edges: a single edge, $P_3$, two disjoint edges. All logged, all integer. With $\le 3$ vertices, the only extra one is the triangle. Basically every graph with $\le 2$ edges is a forest, and forests are always integral, so the triangle is the smallest.

**Coach:** The search is complete. All three graphs with $\le 2$ edges are in the log, and with $\le 3$ vertices the triangle is the only other graph. So the triangle is smallest both by vertices and by edges.

One small flag: "forests are always integral" might well be true, but you haven't proved it. You checked three forests. For *this* problem you don't need the general claim, because the finite list is enough. Keep the two separate.

**Stage 4: CLIMB.** In your triangle argument, **which step used the specific value 3?**

**Student:** The bound $\sum x_e \le |V|/2$. For $|V| = 3$ that's $\tfrac32$, which isn't an integer, but the best matching in an odd cycle $C_{2k+1}$ only has $k$ edges. For even cycles, $|V|/2$ is exactly a perfect matching.

**Coach:** Exactly, and it matches every case in the log, odd and even.

**What the small cases showed:** forests up to 2 edges and $C_4$ have integer LP optima. $C_3$ has the unique LP optimum $x_e = \tfrac12$ with value $\tfrac32$, while its best matching is 1.
**The step that needed generalizing:** the bound $\sum x_e \le |V|/2$ on a cycle is reachable by an integer matching only when $|V|$ is even.
**Trap to remember:** odd vs. even cycles. You generalized twice from one-sided evidence: "always integral" from forests only, and "all cycles fail" from odd cycles only.
**One-line lesson (in your words):** write it in one sentence.

**Student:** The triangle is the smallest graph where the matching LP has no integer optimum, because odd cycles let halves beat every matching, and I should test an even and an odd case before calling a pattern clear.
