**Student:** I have binary variables $x_1, x_2, x_3, y$ and I need linear constraints that force $y = 1$ if and only if $x_1 \le x_2 \le x_3$. I don't really know where to begin.

**Coach:** A good first step with binary logic is to list the cases. There are $8$ choices of $(x_1, x_2, x_3)$. Which of them satisfy $x_1 \le x_2 \le x_3$?

**Student:** $000$, $001$, $011$, $111$. The other four, $100$, $010$, $101$, $110$, don't.

**Coach:** Right. So you need two kinds of constraints: upper bounds that force $y = 0$ on the four bad points, and lower bounds that force $y = 1$ on the four good points. Start with the upper bounds. The chain fails when $x_1 = 1, x_2 = 0$ or when $x_2 = 1, x_3 = 0$. Can you write one inequality for each failure?

**Student:** Maybe $y \le 1 - x_1 + x_2$ and $y \le 1 - x_2 + x_3$?

**Coach:** Exactly. The first right side is $0$ when $x_1 = 1, x_2 = 0$, and at least $1$ otherwise, so it never cuts off a good point. Same for the second. Now the lower bounds. Try to write something that forces $y = 1$ when the chain holds.

**Student:** The chain is $x_1 \le x_2$ and $x_2 \le x_3$, so maybe $y \ge 1 - (x_1 - x_2) - (x_2 - x_3) = 1 - x_1 + x_3$?

**Coach:** Let's test it on a bad point. Take $x = 010$. The right side is $1 - 0 + 0 = 1$, so it forces $y = 1$, but $010$ violates the chain. The problem is that $x_1 - x_2$ can be negative, and that cancels the violation in the other term.

**Student:** Oh, the negative part makes up for it. So that doesn't work.

**Coach:** Right. A reliable way is one lower bound per good point: a constraint that equals $1$ exactly at that point and is at most $0$ at every other point. For a point $p$, the expression $1 - \sum_{i: p_i = 0} x_i - \sum_{i: p_i = 1}(1 - x_i)$ does that. Can you write it for $000$?

**Student:** $y \ge 1 - x_1 - x_2 - x_3$.

**Coach:** Good. The others:

For $001$: $y \ge x_3 - x_1 - x_2$.

For $011$: $y \ge x_2 + x_3 - x_1 - 1$.

For $111$: $y \ge x_1 + x_2 + x_3 - 2$.

**Student:** Let me check $011$: $1 + 1 - 0 - 1 = 1$. And at $010$: $1 + 0 - 0 - 1 = 0$. Okay.

**Coach:** Exactly. I checked all eight points against the full set of six constraints: on each good point the lower bounds force $y = 1$ and the upper bounds allow it, and on each bad point one upper bound forces $y = 0$ and no lower bound exceeds $0$. So the complete formulation is

$y \le 1 - x_1 + x_2$, $y \le 1 - x_2 + x_3$,

$y \ge 1 - x_1 - x_2 - x_3$, $y \ge x_3 - x_1 - x_2$, $y \ge x_2 + x_3 - x_1 - 1$, $y \ge x_1 + x_2 + x_3 - 2$,

with $x_1, x_2, x_3, y \in \{0, 1\}$.

**Student:** Thanks, this is clear now.

**Coach:** You're welcome. In your write-up, include the 8-row table of cases. It's the easiest way to show the constraints are correct.
