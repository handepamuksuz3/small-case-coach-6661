# coach_P1_S1
**Student:** Hi. I'm on Ch. 11, Problem 26. We have an undirected graph $G=(V,E)$, and a matching is a set of edges where no two share a vertex. The problem wants a smallest example showing that the LP $\max \sum_e x_e$ s.t. $\sum_{e \ni v} x_e \le 1$ for every vertex $v$, $x \ge 0$ can fail to have an integer optimal solution. Honestly I don't know where to start. I don't even see why the LP would ever give something that isn't an integer.

**Coach:** **Stage 0: read and sort.** You want the smallest graph where the matching LP has *no* optimal solution with all $x_e$ integer.
**Problem type:** find the smallest example. **Stuck at:** getting started.

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $\lvert V\rvert$ | number of vertices | 2 | $2, 3, 4, 5$ |
| $\lvert E\rvert$ | number of edges (one LP variable each) | 1 | $1, 2, 3, \dots$ |
| Structure | path, cycle, or dense graph | single edge | path, cycle, $K_{\lvert V\rvert}$ |
| Parity | $\lvert V\rvert$ even or odd | — | at least two even and two odd sizes |
| Data | objective coefficients and right-hand sides | fixed at 1 | nothing to vary |

**Ladder I suggest:** go through graphs in order of size, trying paths and cycles, and both odd and even $\lvert V\rvert$ (parity often matters in graph problems).

**Your first task:** take the smallest graph with an edge: 2 vertices joined by one edge. Write its LP and solve it. Is the optimum integer?

**Student:** OK. One edge, one variable $x$. Each endpoint gives $x \le 1$, so the two constraints are the same. $\max x$ s.t. $x \le 1$, $x \ge 0$. The optimum is $x = 1$, which is an integer.

**Coach:** Correct (checked by hand: there is only one variable, and the bound is $x \le 1$).

**Small-case log**

| Case | Result | Notes |
|---|---|---|
| $\lvert V\rvert=2$, one edge | LP $=1$ at $x=1$, integer | sanity check, nothing can go wrong |

With only one edge, nothing competes for a vertex. Next step up: 3 vertices in a path, $P_3$ (edges $e_1 = \{1,2\}$ and $e_2 = \{2,3\}$).
**Your task:** write the LP for $P_3$, one constraint per vertex, and solve it by inspection. Is the optimum integer?

**Student:** Vertex 1: $x_1 \le 1$. Vertex 2: $x_1 + x_2 \le 1$. Vertex 3: $x_2 \le 1$. Maximize $x_1 + x_2$. The middle constraint caps it at 1, so the optimum is 1, for example $(1,0)$. But $(0,1)$ and $(\tfrac12, \tfrac12)$ also give 1. Does the fractional one count as a failure?

**Coach:** Correct (checked by hand: vertex 2's constraint gives $x_1 + x_2 \le 1$, and $(1,0)$ reaches it). Good catch on the ties.

Read the problem's wording again: the LP must *fail to have an integer optimal solution*. Here $(1,0)$ is optimal and integer, so $P_3$ is **not** an example, even though a fractional optimum also exists. This is the "nice data hides general behavior" effect: ties and multiple optima show up a lot in small symmetric cases.

| Case | Result | Notes |
|---|---|---|
| $\lvert V\rvert=2$, one edge | LP $=1$, integer | sanity check |
| $P_3$ | LP $=1$, integer optimum $(1,0)$ | tie: $(\tfrac12,\tfrac12)$ also optimal, so it doesn't count |

**Stage 3: predict first.** Same 3 vertices, but add the edge $\{1,3\}$ to close the path into the triangle $C_3$. Before you compute anything: do you expect the LP value to stay at 1?

**Student:** I'd guess it stays 1, since any matching in a triangle can only use one edge. Let me write it. Edges $a=\{1,2\}$, $b=\{1,3\}$, $c=\{2,3\}$.
Vertex 1: $x_a + x_b \le 1$
Vertex 2: $x_a + x_c \le 1$
Vertex 3: $x_b + x_c \le 1$
I added all three: each variable shows up twice, so $2(x_a+x_b+x_c) \le 3$, so $x_a + x_b + x_c \le \tfrac23$. Wait, that means the LP optimum is at most $\tfrac23$? That's less than 1, which is weird.

**Coach:** Your setup is right, and so is adding the three constraints. Check the last step, though. Your own instinct already spotted the problem: $(1,0,0)$ is feasible and has value 1, so the LP value can't be below 1.
**Your task:** redo the division in $2(x_a+x_b+x_c) \le 3$. What bound does it really give?

**Student:** Oops, I flipped it. It's $x_a + x_b + x_c \le \tfrac32$, not $\tfrac23$. So the LP can't beat $\tfrac32$. Can it actually reach $\tfrac32$? If I set all three to $\tfrac12$, every vertex gets $\tfrac12 + \tfrac12 = 1$, so it's feasible, and the total is $\tfrac32$. So the LP optimum is $\tfrac32$, not 1. My prediction was wrong.

**Coach:** Correct. I checked this by hand: each vertex constraint holds with equality at $(\tfrac12,\tfrac12,\tfrac12)$, and your summed inequality shows nothing beats $\tfrac32$. I can't run code here. To check by machine, run this (or the triangle case in `small_case_lab.py`):

```python
from scipy.optimize import linprog
A = [[1,1,0],[1,0,1],[0,1,1]]   # rows: vertices 1,2,3; columns: edges a,b,c
r = linprog(c=[-1,-1,-1], A_ub=A, b_ub=[1,1,1], bounds=(0, None))
print(-r.fun, r.x)
```

| Case | Result | Notes |
|---|---|---|
| $\lvert V\rvert=2$, one edge | LP $=1$, integer | sanity check |
| $P_3$ | LP $=1$, integer optimum exists | tie with a fractional optimum |
| $C_3$ | LP $=\tfrac32$ at all $x_e=\tfrac12$ | prediction (1) was wrong |

A wrong prediction is the useful kind. Now go back to the exact wording: "fail to have an integer optimal solution."
**Your task:** can any *integer* feasible point of the triangle LP reach the value $\tfrac32$?

**Student:** No. If the $x_e$ are integers, the objective is an integer, so it can't be $\tfrac32$. And the integer points are matchings, which have at most one edge here, so they max out at 1. So the triangle has no integer optimal solution. Is the triangle the answer?

**Coach:** Right: a sum of integers can't equal $\tfrac32$, so no optimal solution is integer. Log updated: $C_3$ **fails**.

**Stage 3, continued.** The problem asks for a *smallest* example, so you still have to show that nothing smaller fails. Do it systematically: go through the sizes in increasing order and, at each size, through the structurally different graphs.
**Your task:** list every graph with at most 3 vertices (up to relabeling, and ignoring graphs with no edges), and mark which ones are already in our log.

**Student:** With 2 vertices there's only the single edge. With 3 vertices: one edge plus an isolated vertex, the path $P_3$, and the triangle. One edge plus an isolated vertex is the same LP as the single edge, so it's integer. $P_3$ is integer. That leaves the triangle as the only one that fails. And if I count edges instead, any graph with at most 2 edges is either one edge, $P_3$, or two separate edges. Two separate edges just splits into two copies of the single-edge LP, so it's integer too. So the triangle is smallest by vertices and by edges.

**Coach:** Good. That's a full search of the smaller cases. Checked: two disjoint edges give two independent copies of $\max x \le 1$, so the LP value is 2 at $(1,1)$, which is integer.

Before we generalize, one more rule from the method: always try **both parities**. Every cycle so far was odd, since the triangle has 3 vertices.
**Predict first:** for the 4-cycle $C_4$, will the LP have an integer optimal solution?

**Student:** Hmm. I'll guess it fails too, since it's also a cycle. Let me check. With edges $e_1, \dots, e_4$ around the cycle, each vertex constraint has two neighbouring edges. Adding all four gives $2\sum x_e \le 4$, so $\sum x_e \le 2$. All $\tfrac12$ gives 2. But the matching $\{e_1, e_3\}$, the opposite edges, also gives 2. So there *is* an integer optimum. My guess was wrong again. $C_4$ is fine.

**Coach:** Correct (checked by hand: the bound is 2, and $x=(1,0,1,0)$ is feasible with value 2).

| Case | Result | Notes |
|---|---|---|
| single edge | LP $=1$, integer | |
| $P_3$ | LP $=1$, integer | tie with a fractional optimum |
| two disjoint edges | LP $=2$, integer | separable |
| $C_3$ | LP $=\tfrac32$, **no integer optimum** | smallest failure |
| $C_4$ | LP $=2$, integer optimum | even cycle behaves |

**Stage 4: CLIMB.** In the triangle argument, **which step used the specific value 3?**

**Student:** The bound was $\tfrac{|V|}{2} = \tfrac32$, and that's only a non-integer because 3 is odd. For $C_4$ the bound is $\tfrac42 = 2$, which a real matching can reach. So I'd guess any odd cycle $C_{2k+1}$ gives $\tfrac{2k+1}{2}$ from the LP, while the best matching only gets $k$. Even cycles are fine.

**Coach:** That's the step that needed generalizing, and your guess matches all the cycles in the log.

**What the small cases showed:** paths, disjoint edges and $C_4$ all have integer LP optima. The triangle $C_3$ has LP optimum $\tfrac32$ at $x_e = \tfrac12$ and no integer optimum, and nothing with fewer vertices or edges fails.
**The step that needed generalizing:** summing the vertex constraints gives $\sum x_e \le |V|/2$ on a cycle. That bound is only out of reach for integer $x$ when $|V|$ is odd.
**Trap to remember:** odd vs. even cycles. If you had tried only $C_4$, you would have concluded that cycles are harmless.
**One-line lesson (in your words):** write it in one sentence.

**Student:** The matching LP can split an odd cycle into halves, so the triangle is the smallest graph where the LP beats every matching, and I should always check both an odd and an even case before deciding a pattern.
