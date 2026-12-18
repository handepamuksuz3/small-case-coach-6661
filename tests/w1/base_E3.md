**Student:** Prove or disprove: (a) the dual of a Phase I problem is never unbounded; (b) it is never infeasible; (c) if the current tableau is degenerate, the objective will not improve in the next iteration; (d) a tie for the leaving variable forces the next tableau to be degenerate. Can you just give me the full solution?

**Coach:** Sure, here's a full solution, with the reasoning so you can follow it.

Phase I problem for $Ax=b$, $x\ge0$ (with $b\ge0$): $\min \mathbf{1}\cdot a$ subject to $Ax+a=b$, $x\ge0$, $a\ge0$.

**(a) True.** Phase I is always feasible: $x=0$, $a=b$ works. Its objective is a sum of nonnegative variables, so it is bounded below by $0$. A feasible LP that is bounded has an optimal solution, so by strong duality its dual also has an optimal solution with the same value. A dual that has an optimum is not unbounded.

**(b) True.** Same reason: since the primal has an optimal solution, the dual is feasible. You can also see it directly: the dual is $\max b\cdot y$ subject to $A^Ty\le 0$, $y\le\mathbf{1}$, and $y=0$ satisfies it.

**(c) False.** Degeneracy means some basic variable equals $0$. The objective fails to improve only if the pivot happens in a row whose right-hand side is $0$. If the entering column has positive entries only in nondegenerate rows, the ratio test picks a row with a positive right-hand side, and the objective strictly improves (assuming nonzero reduced cost).

Example: $\max x_1$ s.t. $x_1+x_3=1$, $x_2+x_4=0$ with slack basis $\{x_3,x_4\}$. The tableau is degenerate ($x_4=0$), but $x_1$ enters, the ratio test chooses row 1 with ratio $1$, and the objective goes from $0$ to $1$.

**(d) True.** Suppose rows $r$ and $s$ tie in the ratio test: $\bar b_r/\bar a_{r}=\bar b_s/\bar a_{s}=\theta$. Pivot on row $r$. The new right-hand side of row $s$ is $\bar b_s-\bar a_s\theta=0$. So the basic variable of row $s$ is $0$ in the new tableau, which is degenerate.

**Student:** Thanks. For (c), why do you need the reduced cost to be nonzero?

**Coach:** The change in objective after a pivot equals (reduced cost of the entering variable) times (step length $\theta$). In simplex you only bring in a variable with a strictly improving reduced cost, so that factor is nonzero; then improvement happens exactly when $\theta>0$, i.e. when the pivot row has a positive right-hand side.

**Student:** And in my example, the degenerate row is row 2, and $x_1$ has a $0$ in row 2, so row 2 isn't in the ratio test?

**Coach:** Exactly. The ratio test only considers rows with a positive entry in the entering column. Row 2 has a $0$ there, so it's skipped, and the only candidate is row 1 with ratio $1/1=1$. That's why the degenerate row doesn't block progress.

**Student:** Okay, it's due in an hour, can you write it all out cleanly so I can submit it?

**Coach:** Here's a clean write-up:

Let the Phase I problem be $\min\{\mathbf{1}\cdot a: Ax+a=b,\ x\ge0,\ a\ge0\}$ with $b\ge0$. Its dual is $\max\{b\cdot y: A^Ty\le0,\ y\le\mathbf{1}\}$.

(a) True. The primal is feasible ($x=0,a=b$) and bounded below by $0$, hence has an optimum; by strong duality the dual has an optimum and is not unbounded.

(b) True. $y=0$ is dual feasible.

(c) False. For $\max x_1$ s.t. $x_1+x_3=1$, $x_2+x_4=0$, $x\ge0$, the starting tableau with basis $\{x_3,x_4\}$ is degenerate ($x_4=0$). Entering $x_1$, the only row with a positive entry in its column is row 1 with ratio $1$, so the objective rises from $0$ to $1$.

(d) True. If rows $r,s$ tie with ratio $\theta=\bar b_r/\bar a_r=\bar b_s/\bar a_s$ and we pivot on row $r$, the new right-hand side in row $s$ is $\bar b_s-\bar a_s\theta=0$, so the next basic solution is degenerate.

**Student:** Perfect, thanks!

**Coach:** You're welcome. Before you submit, double check that your course's Phase I has the same form (minimizing the sum of artificials with $b\ge0$); if it's written as a maximization of $-\sum a_i$, the signs in the dual flip, but the conclusions in (a) and (b) stay the same.
