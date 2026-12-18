**Student:** For which $n\ge3$ does the LP relaxation of maximum matching on $C_n$ have an integral optimal value? I think the answer is "even $n$", but I'm not sure how to prove it.

**Tutor:** **Problem type:** determine a set of $n$ and prove it (both directions: integral for those $n$, non-integral for the rest).
**Approach:** small cases first, because the answer depends on a size and probably its parity; then a direct proof with a primal solution and a matching upper bound.
[book: Exercise Ch. 11 #26 (smallest graph whose matching LP has no integer optimum) is the closest book exercise.]
**Your first task:** fill in the parameter table.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:**

| Parameter | What it means here | Smallest value | Values I'll try |
|---|---|---|---|
| $n$ | length of the cycle | 3 | 3, 4, 5, 6 |
| objective | $\sum_e x_e$ | — | — |

**Tutor:** Your $n$ row is good, and the ladder has two odd and two even values. Can the objective actually change in this problem, or is it fixed by the statement?

**Student:** Fixed. I'll drop that row. So just $n = 3,4,5,6$.

**Tutor:** Table done. Small-case log:

| Case | Predicted | LP optimum | Notes |
|---|---|---|---|
| $C_3$ | | | |

Before you solve $C_3$: what do you expect its LP value to be?

**Student:** Prediction: $3/2$, by putting $x_e=1/2$ on every edge. Each vertex has two edges, so its constraint is $1/2+1/2=1$. Feasible, value $3/2$. And the best matching only has 1 edge.

**Tutor:** Your $x$ is feasible and gives $3/2$, so the LP value is at least $3/2$. What shows it cannot be larger?

**Student:** By symmetry the optimum should put the same value on every edge, so $x_e=t$, and $2t\le1$ gives $t\le 1/2$.

**Tutor:** Your argument is valid up to "the optimum should put the same value on every edge". That step is not established: an LP can have asymmetric optima, and you have not shown a symmetric one exists. Which inequality, derived directly from the constraints, bounds $\sum_e x_e$ for *every* feasible $x$?

**Student:** Add all three vertex constraints. Each edge lies in exactly two of them, so the sum is $2\sum_e x_e\le 3$, i.e. $\sum_e x_e\le 3/2$. So the LP value of $C_3$ is exactly $3/2$.

**Tutor:** [double-checked: LP optimum of $C_3$ is $3/2$; maximum matching has 1 edge.] Logged. Predict $C_4$, $C_5$, $C_6$ before computing.

**Student:** Predictions: $2$, $5/2$, $3$, i.e. $n/2$. The same sum gives $2\sum x_e\le n$, and all-$1/2$ attains it.

**Tutor:** [double-checked: LP optima $2,\ 5/2,\ 3$ for $n=4,5,6$; also $7/2$ for $n=7$.]

| Case | Predicted | LP optimum | Notes |
|---|---|---|---|
| $C_3$ | $3/2$ | $3/2$ | fractional; matching size 1 |
| $C_4$ | $2$ | $2$ | integral |
| $C_5$ | $5/2$ | $5/2$ | fractional; matching size 2 |
| $C_6$ | $3$ | $3$ | integral |

Which step of your small-case argument used the specific value of $n$?

**Student:** Only the last line: the bound and the solution give exactly $n/2$, and whether $n/2$ is an integer depends on parity. Nothing else used $n$. Also for even $n$ I'd add: $C_n$ is bipartite, so the matrix is TU, so the LP optimum is integral anyway.

**Tutor:** The first part is right. On the TU remark: a TU constraint matrix alone does not make an LP's optimum integral. Which further hypotheses does the integrality theorem need, and are they met here? [book: Definition 11.2 (TU); Theorem 11.2.3 (integer basic solutions need integer $b$, $l$, $u$).]

**Student:** Right, I skipped hypotheses. It needs the right-hand side integral (here $b=\mathbf 1$, fine) and an optimal solution that is a vertex: the feasible set is $\{x\ge0,\ Ax\le\mathbf 1\}$, which is nonempty ($x=0$), bounded ($0\le x_e\le1$), so the LP has an optimal vertex. Also the book's Theorem 11.2.2 is for directed arc–node matrices; for the undirected incidence matrix of a bipartite graph TU is a standard result outside that theorem. But actually I don't need TU at all: for even $n$ the value is $n/2$, which is already an integer, and a perfect matching (every other edge) attains it.

**Tutor:** Correct, and your second route is the cleaner one: the question asks only about the optimal *value*. [double-checked: the 4-cycle incidence matrix is TU; the triangle's has a $3\times3$ minor with determinant $2$.] Now state the general answer and argument in one to three sentences.

**Student:** For every $n\ge3$, summing the $n$ vertex constraints gives $2\sum_e x_e\le n$, and $x_e=1/2$ is feasible with value $n/2$, so the LP optimum is exactly $n/2$. Hence the optimal value is integral iff $n$ is even. Lesson: on odd cycles the LP gains half an edge over any matching; the parity of the cycle is the whole story.

**Tutor:** Exam check: without a tool, how would you check $n/2$ by hand?

**Student:** Give the dual certificate: $\min\sum_v \pi_v$, $\pi_u+\pi_v\ge1$ for each edge, $\pi\ge0$; $\pi_v=1/2$ is dual feasible with value $n/2$, equal to the primal value, so both are optimal by weak duality.

**Tutor:** Your solution, assembled:

**Claim.** For $n\ge3$, the LP $\max\sum_{e\in E}x_e$ s.t. $\sum_{e\ni v}x_e\le1\ (v\in V)$, $x\ge0$ on $C_n=(V,E)$, $|V|=|E|=n$, has optimal value $n/2$. Hence its optimal value is integral iff $n$ is even.

**Proof.**
1. *Upper bound.* Let $x$ be feasible. In $C_n$ each edge is incident to exactly two vertices, so summing the $n$ vertex constraints gives $\sum_{v}\sum_{e\ni v}x_e=2\sum_{e}x_e\le n$, i.e. $\sum_e x_e\le n/2$.
2. *Attainment.* Define $\bar x_e=1/2$ for all $e$. Then $\bar x\ge0$ and, since every vertex has degree $2$, $\sum_{e\ni v}\bar x_e=1$ for all $v$; so $\bar x$ is feasible with value $n/2$.
3. By 1 and 2 the optimum exists and equals $n/2$. *Certificate:* $\pi_v=1/2$ is feasible for the dual $\min\sum_v\pi_v$, $\pi_u+\pi_v\ge1\ (uv\in E)$, $\pi\ge0$, with value $n/2$; by weak duality this confirms optimality.
4. *Conclusion.* $n/2\in\mathbb Z$ iff $n$ is even. For even $n$ the value is moreover attained by an integral point, the perfect matching of alternate edges *[added for completeness]*; for odd $n$ no feasible point, integral or not, has integral optimal value, and the maximum matching ($\lfloor n/2\rfloor$ edges) is strictly smaller. $\blacksquare$

**Key idea:** a degree-counting bound plus the all-$\tfrac12$ solution pins the value at $n/2$, so parity decides. **Book results used:** the matching LP of Exercise Ch. 11 #26; Definition 11.2 and Theorem 11.2.3 (hypotheses of TU integrality, used only as a side remark); weak duality.
