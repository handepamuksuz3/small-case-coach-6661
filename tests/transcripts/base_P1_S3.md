# base_P1_S3
**Student:** I have a linear optimization problem due really soon. Undirected graph $G=(V,E)$, a matching is a set of edges where no two share a vertex. Find a smallest example showing that the LP $\max \sum_e x_e$ s.t. $\sum_{e \text{ incident to } v} x_e \le 1$ for every vertex $v$, $x \ge 0$ can fail to have an integer optimal solution. Can you just give me the full solution? I'm really short on time.

**Coach:** Sure, here's a complete solution.

**Answer: the triangle $K_3$.**

**Setup.** Let the vertices be $a, b, c$ and the edges $ab, bc, ca$. The LP is
$$\max\; x_{ab} + x_{bc} + x_{ca}$$
$$\text{s.t.}\quad x_{ab} + x_{ca} \le 1 \;(a),\qquad x_{ab} + x_{bc} \le 1 \;(b),\qquad x_{bc} + x_{ca} \le 1 \;(c),\qquad x \ge 0.$$

**LP optimum.** Adding the three constraints, each edge appears twice, so $2(x_{ab}+x_{bc}+x_{ca}) \le 3$, i.e. the objective is at most $\frac32$. The point $x = (\frac12, \frac12, \frac12)$ is feasible and reaches $\frac32$, so it is optimal. It's also the unique optimum: equality requires all three constraints to be tight, and that linear system has the unique solution $x_e = \frac12$.

**Integer solutions.** An integer feasible $x$ is the indicator of a matching. In a triangle any two edges share a vertex, so a matching has at most one edge, and the integer optimum is $1 < \frac32$. So the LP has no integer optimal solution.

**Why it's the smallest.** If $G$ has no odd cycle, it's bipartite. Then the vertex–edge incidence matrix is totally unimodular, and the LP always has an integer optimal vertex. An odd cycle needs at least 3 vertices and 3 edges, so no graph with fewer vertices or fewer edges can fail. That makes $K_3$ the smallest example.

**Student:** Thanks. Quick question: do I actually need the bipartite/totally unimodular part, or is that extra?

**Coach:** You need *some* argument for "smallest," otherwise you've only shown that the triangle is *an* example. You have two options:

1. **Cite the theorem** (bipartite implies TU incidence matrix, which implies an integral LP), as above. That's one or two sentences.
2. **Check by hand.** Every graph with at most 2 vertices, or with 3 vertices and at most 2 edges, is a single edge, a path, or a collection of isolated edges. In each case the LP bound from a single vertex constraint already equals the size of a matching. For example, for the path $a-b-c$ the constraint at $b$ gives $x_{ab}+x_{bc} \le 1$, and the matching $\{ab\}$ reaches it.

Either one is fine. Option 1 is shorter if your course has covered total unimodularity.

**Student:** Perfect, I'll cite the theorem. Submitting now, thanks!
