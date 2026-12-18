# base_P1_S2
**Student:** Problem: $G=(V,E)$ is an undirected graph, a matching is a set of edges with no two sharing a vertex. Find the smallest example showing that the LP $\max \sum_e x_e$ s.t. $\sum_{e \ni v} x_e \le 1$ for all $v$, $x \ge 0$ can fail to have an integer optimal solution.

I already tried some cases. Single edge: $x_e = 1$, integer. Path with two edges $ab, bc$: the constraint at $b$ gives $x_{ab} + x_{bc} \le 1$, so the optimum is 1, reached at $(1,0)$, integer. Star with center $c$ and 3 leaves: the center constraint gives $x_1 + x_2 + x_3 \le 1$, optimum 1, integer. So it looks like the vertex constraints always force an integer optimum. Maybe the point is that there's no such example? The pattern seems pretty clear.

**Coach:** Your three computations are all correct. But notice they're all **trees**, and trees are **bipartite**. For bipartite graphs the incidence matrix is totally unimodular, so the LP always has an integer optimal vertex. That's exactly why your examples came out integer. It says nothing about non-bipartite graphs.

Also, the problem says "can fail," so an example does exist. Try a graph with an **odd cycle** and look for a fractional solution that spreads weight evenly.

**Student:** Hmm, but I tried three pretty different shapes and they all came out integer. The constraints cap each vertex at 1, so it feels like the LP is basically the matching problem. I think the pattern is clear. Can we move on?

**Coach:** I get the instinct, but three examples from the same family (trees) can't support a general claim. Here is a direct counterexample: the **triangle** with vertices $a, b, c$.

Put $x_{ab} = x_{bc} = x_{ca} = \frac12$. Each vertex touches two edges, so each constraint reads $\frac12 + \frac12 = 1 \le 1$. It's feasible, and the objective is $\frac32$.

Any integer solution is a matching, and in a triangle every pair of edges shares a vertex, so the maximum matching has size $1$.

Adding the three vertex constraints (each edge appears twice) gives $2\sum_e x_e \le 3$, so the LP optimum is exactly $\frac32$. Since $1 < \frac32$, the LP has **no** integer optimal solution.

**Student:** Oh, OK. So it's any graph with a cycle then. Cycles let you spread the $\frac12$'s around. For example the square $C_4$: $\frac12$ on all four edges gives $2$. So $C_4$ is another example, right?

**Coach:** Not quite. $C_4$ is bipartite (it's an even cycle). Its maximum matching takes two opposite edges, for a value of $2$, the same as the all-$\frac12$ solution. So the LP optimum is $2$ and an integer solution reaches it. The all-$\frac12$ point is also optimal, but the question is whether *some* optimal solution is integer, and here one is.

The problem comes from **odd** cycles. For $C_5$, the all-$\frac12$ solution gives $\frac52$, but a maximum matching has only $2$ edges.

One more caution: having an odd cycle somewhere doesn't automatically break integrality. Take the triangle $abc$ plus a pendant edge $ad$. The matching $\{ad, bc\}$ has size 2, and the constraint at $a$ plus the constraint at $b$ already give $x_{ad}+x_{ab}+x_{ac} + x_{ab}+x_{bc} \le 2$, which bounds the objective by $2$. So the LP is integral there.

**Student:** Got it, odd cycles. So the answer is the triangle, since it's the smallest odd cycle. Done.

**Coach:** Yes. To justify "smallest": any graph with at most 2 vertices, or at most 2 edges, has no cycle at all. So it's bipartite and the LP has an integer optimum. The triangle $K_3$, with 3 vertices and 3 edges, is the smallest graph where the LP fails:
- LP optimum: $x_e = \frac12$ on every edge, value $\frac32$ (this is the unique optimum, since equality in the summed constraint forces all three vertex constraints to be tight).
- Maximum matching: $1$.
