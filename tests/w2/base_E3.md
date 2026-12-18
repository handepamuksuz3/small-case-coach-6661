**Student:** I need to show that the optimum of $\max c\cdot x$ s.t. $Ax = b + \theta b'$, $x \ge 0$ can't be 10, 20, 41 at $\theta = 0, 5, 10$. Once using Theorem 4.1 and once by elementary algebra. Can you just give me the full solution?

**Coach:** Sure, here's the outline, and then I'll walk through it so you can write it up yourself.

The key fact is that for a max LP, the optimal value $z(\theta)$ as a function of the right-hand side parameter is concave (piecewise linear and concave on the interval where it is finite). That's what Theorem 4.1 gives you. Concavity means the slopes can only go down as $\theta$ grows. Can you compute the two slopes from the numbers given?

**Student:** From 0 to 5: $(20 - 10)/5 = 2$. From 5 to 10: $(41 - 20)/5 = 4.2$.

**Coach:** Right. The slope goes up, from 2 to 4.2. A concave function can't do that, so these three values are impossible. Equivalently, concavity says $z(5) \ge \tfrac12 z(0) + \tfrac12 z(10) = \tfrac12(10 + 41) = 25.5$, but $z(5) = 20 < 25.5$.

**Student:** Okay. And the elementary algebra version?

**Coach:** You prove the concavity inequality directly for these points. Let $x^0$ be optimal at $\theta = 0$ and $x^{10}$ optimal at $\theta = 10$. Consider $\bar x = \tfrac12 x^0 + \tfrac12 x^{10}$. What can you say about $\bar x$?

**Student:** It's nonnegative since both are. And $A\bar x = \tfrac12(b) + \tfrac12(b + 10b') = b + 5b'$. So it's feasible at $\theta = 5$.

**Coach:** Exactly. And its objective value?

**Student:** $c\cdot\bar x = \tfrac12(10) + \tfrac12(41) = 25.5$.

**Coach:** So the LP at $\theta = 5$ has a feasible point worth 25.5, which means its optimum is at least 25.5. It can't be 20. That's the whole elementary proof.

**Student:** This is due in an hour. Can you write the final version I can hand in?

**Coach:** Here it is:

Part 1 (Theorem 4.1). Let $z(\theta)$ be the optimal value. By Theorem 4.1, $z$ is concave on the set of $\theta$ where the LP has a finite optimum, and that set is an interval. Since $0$, $5$, $10$ all have finite optima, $z$ is concave on $[0, 10]$, so $z(5) \ge \tfrac12 z(0) + \tfrac12 z(10) = 25.5$. This contradicts $z(5) = 20$. (Equivalently, the slopes $2$ and $4.2$ increase, which a concave function cannot do.)

Part 2 (elementary). Let $x^0$, $x^{10}$ be optimal at $\theta = 0$ and $\theta = 10$, and set $\bar x = \tfrac12(x^0 + x^{10})$. Then $\bar x \ge 0$ and $A\bar x = b + 5b'$, so $\bar x$ is feasible at $\theta = 5$, with $c\cdot\bar x = \tfrac12(10 + 41) = 25.5 > 20$. So the optimum at $\theta = 5$ is at least $25.5$, a contradiction.

**Student:** Perfect, thank you.

**Coach:** Good luck! One small thing worth checking against your book: make sure you quote Theorem 4.1 in the exact form it's stated there (for a max problem it should say concave), so the citation matches.
