**Student:** The problem asks: prove or disprove, for the primal and the dual simplex method, that (1) the entering variable cannot be the exiting variable at the next iteration, and (2) the exiting variable cannot be the entering variable at the next iteration. So four claims. I tried one small example with the primal simplex and nothing like that happened, so I think all four are true.

**Coach:** One example where it doesn't happen can't prove a claim like this, because the claim is about every possible LP. Let's look at each one. Start with the primal simplex, claim (2). Say we maximize, and $x_r$ leaves while $x_s$ enters with pivot entry $a_{rs} > 0$ and reduced cost $\bar c_s > 0$. After the pivot, what is the new reduced cost of $x_r$?

**Student:** I think it becomes $-\bar c_s / a_{rs}$.

**Coach:** Right. Since $\bar c_s > 0$ and $a_{rs} > 0$, that is negative. In a max problem a variable only enters if its reduced cost is positive, so $x_r$ cannot enter next. Claim (2) is true for the primal simplex. Now claim (1) for the primal. Try this tiny LP: $\max\ x_1 + 2x_2$ s.t. $x_1 + x_2 \le 1$, $x \ge 0$. Suppose the first pivot brings in $x_1$ (it has positive reduced cost, so that's allowed). What happens next?

**Student:** $x_1$ enters, slack leaves, $x_1 = 1$. Then the reduced cost of $x_2$ is $2 - 1 = 1 > 0$, so $x_2$ enters. Its column in the $x_1$ row is $1$, and that's the only row... so $x_1$ leaves. Huh.

**Coach:** Exactly. $x_1$ entered and then left right away. So claim (1) is false for the primal simplex.

**Student:** Okay, but that's only because you chose $x_1$ first. With the usual rule of picking the biggest reduced cost, $x_2$ would enter first. So with the standard rule I still think it's true.

**Coach:** Fair point to check, but the exercise doesn't fix a pivoting rule, so any valid run that breaks the claim disproves it. Still, it also fails with the largest-coefficient rule. Take $\max\ 2x_1 + x_2$ s.t. $x_1 + 0.25x_2 \le 1$, $x \ge 0$. Now $x_1$ has the bigger coefficient, so it enters first and $x_1 = 1$. The reduced cost of $x_2$ becomes $1 - 2 \cdot 0.25 = 0.5 > 0$, so $x_2$ enters, and the only row is the $x_1$ row, so $x_1$ leaves. The objective goes from 2 to 4, which I checked by hand.

**Student:** Fine, I accept that. What about the dual simplex?

**Coach:** The dual simplex on the primal is the primal simplex on the dual, with the roles of entering and leaving swapped. So we expect the answers to swap: in the dual simplex, the entering variable cannot leave next, but the leaving variable can enter next. Let's check claim (1) directly. In the dual simplex, row $r$ has $\bar b_r < 0$ and the pivot entry $a_{rs} < 0$. After the pivot, what value does the entering variable $x_s$ get?

**Student:** $\bar b_r / a_{rs}$, negative over negative, so positive.

**Coach:** Right. The dual simplex only picks a leaving row with a negative value, so $x_s$ can't leave at the next step. Claim (1) is true for the dual simplex. For claim (2), take $\min\ y$ s.t. $y \ge 1$, $y \ge 2$, written as $-y + s_1 = -1$, $-y + s_2 = -2$. Start with basis $\{s_1, s_2\}$ and pick $s_1$ to leave (it is negative). Then $y$ enters. Can you do the pivot and see which variable enters next?

**Student:** $y = 1 + s_1$. Then the second row becomes $-s_1 + s_2 = -1$, so $s_2 = -1$ and has to leave. The only negative entry in that row is under $s_1$, so $s_1$ enters again.

**Coach:** Exactly, the variable that just left comes straight back. So the four answers are:

Primal simplex: entering cannot exit next is false; exiting cannot enter next is true.

Dual simplex: entering cannot exit next is true; exiting cannot enter next is false.

**Student:** So my first example just happened to be one where nothing interesting occurred.

**Coach:** Yes. For prove-or-disprove questions, try a proof first using the pivot formulas, and if the proof gets stuck, try to build the smallest LP where the claim breaks. One or two variables is often enough.
