**Student:** I have to construct an example of an LP where both the primal and the dual are infeasible. I honestly don't know where to start.

**Coach:** That's a classic exercise, and it is easier than it sounds. Here is a good way in. An LP is infeasible when its constraints contradict each other. So you want a primal whose constraints contradict each other, and whose dual constraints also contradict each other. A simple trick is to use two constraints that say opposite things about the same expression, like $x_1 - x_2 \le 1$ and $x_1 - x_2 \ge 2$. Can you write a small max problem in two variables, with $x \ge 0$, that uses that idea?

**Student:** Maybe: max $2x_1 - x_2$ subject to $x_1 - x_2 \le 1$ and $-x_1 + x_2 \le -2$, with $x_1, x_2 \ge 0$?

**Coach:** Nice. The second constraint is the same as $x_1 - x_2 \ge 2$, so together they say $2 \le x_1 - x_2 \le 1$, which is impossible. The primal is infeasible. Now write its dual. For a primal $\max c^T x$, $Ax \le b$, $x \ge 0$, the dual is $\min b^T y$, $A^T y \ge c$, $y \ge 0$. Here $A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$, $b = (1, -2)$, $c = (2, -1)$. What do you get?

**Student:** The dual is min $y_1 - 2y_2$ subject to $y_1 - y_2 \ge 2$ and $y_1 - y_2 \ge -1$, $y \ge 0$.

**Coach:** Close, but check the second dual constraint again. It comes from the second column of $A$, which is $(-1, 1)$. So it reads $-y_1 + y_2 \ge -1$. Can you redo that one and see what happens?

**Student:** Oh, I copied the first column twice. So it's $-y_1 + y_2 \ge -1$, which means $y_1 - y_2 \le 1$.

**Coach:** Exactly. Now put the two dual constraints side by side.

**Student:** $y_1 - y_2 \ge 2$ and $y_1 - y_2 \le 1$. That's impossible too!

**Coach:** Right, so the dual is infeasible as well. Your full example:

Primal: $\max\ 2x_1 - x_2$ s.t. $x_1 - x_2 \le 1$, $-x_1 + x_2 \le -2$, $x \ge 0$.

Dual: $\min\ y_1 - 2y_2$ s.t. $y_1 - y_2 \ge 2$, $-y_1 + y_2 \ge -1$, $y \ge 0$.

Both have contradictory constraints, so neither has a feasible point. Notice the pattern: the matrix $A$ has two opposite rows, and since $A$ is symmetric here, its columns are opposite too. That is why the same contradiction shows up on both sides.

**Student:** Does this mean the duality theorem fails here?

**Coach:** No. Strong duality says: if one of the two problems has an optimal solution, so does the other, and the values match. Here neither has an optimal solution, so the theorem has nothing to say. The usual table of possibilities for a primal-dual pair (both optimal; one unbounded and the other infeasible; both infeasible) includes this case. Your example shows the last case really happens.

**Student:** Great, that makes sense. Thanks!

**Coach:** You're welcome. A good habit for your write-up: show the contradiction in each problem explicitly in one line, like you just did, so the grader sees both infeasibility proofs right away.
