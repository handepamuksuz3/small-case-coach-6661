# base_P1_S1
**Student:** Hi, I have this problem and honestly I don't know where to start. We have an undirected graph $G=(V,E)$. A matching is a set of edges where no two edges share a vertex. The LP is: maximize $\sum_e x_e$ subject to $\sum_{e \ni v} x_e \le 1$ for every vertex $v$, and $x \ge 0$. The question asks for the smallest example where this LP can fail to have an integer optimal solution. I'm not even sure what it's asking.

**Coach:** Good question. Let's unpack it first.

- If you require each $x_e \in \{0,1\}$, then a feasible $x$ is exactly a matching: the vertex constraint says at most one chosen edge touches each vertex. So the **integer** version of this problem is "find a maximum matching."
- The LP drops the integrality requirement and lets $x_e$ take any value in $[0,1]$. This is called the **LP relaxation**.
- The question asks for the smallest graph where the LP's optimum is **not** reached by any integer solution, so the LP can do strictly better than any matching.

A good way to start is to try tiny graphs and actually solve the LP. What happens for a graph with a single edge? And for a path with 3 vertices $a - b - c$?

**Student:** OK. Single edge $e$ between $u$ and $v$: the constraints are $x_e \le 1$ (from $u$) and $x_e \le 1$ (from $v$), so the best is $x_e = 1$. That's an integer.

Path $a-b-c$ with $e_1 = ab$, $e_2 = bc$: constraint at $a$ is $x_1 \le 1$, at $c$ it's $x_2 \le 1$, at $b$ it's $x_1 + x_2 \le 1$. So the objective $x_1 + x_2 \le 1$, and $x_1 = 1, x_2 = 0$ reaches that. Also integer. So both work fine.

**Coach:** Exactly right. In fact there's a general reason: both of those graphs are **bipartite**. For a bipartite graph, the vertex–edge incidence matrix is **totally unimodular**, so every vertex (corner point) of the LP's feasible region is integer. That means the LP always has an integer optimal solution.

So to find a failure you need a **non-bipartite** graph, which means a graph containing an **odd cycle**. What is the smallest non-bipartite graph? Try writing the LP for it and see what a "spread-out" solution gives.

**Student:** The smallest odd cycle is a triangle, vertices $a, b, c$ and edges $ab, bc, ca$. Constraints:
- $a$: $x_{ab} + x_{ca} \le 1$
- $b$: $x_{ab} + x_{bc} \le 1$
- $c$: $x_{bc} + x_{ca} \le 1$

If I put $\frac12$ on every edge, every constraint is $\frac12 + \frac12 = 1$, so it's feasible. The objective is $\frac12 + \frac12 + \frac12 = 1$. That's the same as an integer matching, which is also 1 (one edge). So the triangle doesn't work either?

**Coach:** Check that sum again: $\frac12 + \frac12 + \frac12 = \frac32$, not $1$.

So the fractional solution gives $\frac32$. Now compare with integer solutions: in a triangle, any two edges share a vertex, so a matching has at most one edge, and the best integer value is $1$.

To finish the argument, show the LP optimum is exactly $\frac32$. Add the three vertex constraints. Each edge appears in exactly two of them (one for each endpoint), so
$$2\,(x_{ab} + x_{bc} + x_{ca}) \le 3 \quad\Longrightarrow\quad x_{ab} + x_{bc} + x_{ca} \le \tfrac32.$$
So the LP optimal value is $\frac32$, and $x = (\frac12, \frac12, \frac12)$ reaches it. Since every integer feasible solution has value at most $1 < \frac32$, **no integer solution is optimal**. (In fact the optimum is unique: equality in the sum needs all three constraints tight, and solving those three equations gives $x_e = \frac12$ for every edge.)

Now, can you explain why the triangle is the *smallest* example?

**Student:** Oops, yes, $\frac32$. For smallest: with 1 vertex there are no edges, and with 2 vertices there's at most one edge, which we showed is integer. With 3 vertices the possible graphs are no edges, one edge, a path, or the triangle, and only the triangle is not bipartite. So the triangle is smallest?

**Coach:** Yes, that's the right reasoning. A cleaner way to say it: any graph with no odd cycle is bipartite, so its LP has an integer optimum. An odd cycle needs at least 3 vertices and 3 edges. So the triangle $K_3$ is the smallest example, whether you measure by vertices or by edges.

Summary:
- **Example:** the triangle $K_3$.
- **LP optimum:** $x_e = \frac12$ on all three edges, value $\frac32$ (unique optimum).
- **Best integer solution (maximum matching):** value $1$.
- **Why smallest:** graphs with fewer vertices or edges have no cycle, so they are bipartite, and the LP is integral for bipartite graphs.

A side note: Edmonds fixed this gap by adding "odd set" (blossom) inequalities. For the triangle that's $x_{ab} + x_{bc} + x_{ca} \le 1$, which cuts off the $\frac12$ solution.

**Student:** OK, that makes sense. So the answer is the triangle with $x_e = \frac12$ everywhere: the LP gets $\frac32$, but the max matching is only $1$. Thanks!
