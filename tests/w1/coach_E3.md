**Student:** Ch. 5 #28, four prove-or-disprove parts: (a) the dual of a Phase I problem is never unbounded, (b) never infeasible, (c) if the current tableau is degenerate, the objective won't improve next iteration, (d) a tie for the leaving variable forces the next tableau to be degenerate. Can you just give me the answers with short proofs?

**Coach:** I won't write them out: the aim is that you own these four arguments, and on the exam it's just you. But four short parts shrink very well, so this can go fast. **Problem type:** prove or disprove, four times. **Where you are:** not started, as far as I can tell; what have you tried? **Your first task:** fill in the parameter table:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Haven't tried anything. OK: number of constraints $m$, smallest 1. Number of variables $n$, smallest 1. Try $m=1,n=1$ for (a),(b) and $n=2$ for (c),(d) so I can draw it.

**Coach:** Good. Look at the Phase I problem itself: is there anything about the *original* LP that could go one way or the other and might change Phase I?

**Student:** Whether the original is feasible or not. Phase I is exactly testing that. Adding a row: original feasible / infeasible.

**Coach:** Logged. For (c) and (d), think about a degenerate tableau: what in the pivot step decides whether you move or not? Any quantity there whose sign or value you could vary?

**Student:** The ratio test. In the degenerate row the RHS is 0, so the ratio is $0/a$... but only if the entry $a$ in the entering column is positive. So the sign of that entry. And for (d), the value of the tied ratio, I guess.

**Coach:** That's the full table. Stage 2, SOLVE, on (a) and (b). Before solving: what do you know about the Phase I primal (minimize the sum of artificials) before you compute anything? Is it feasible, and is it bounded?

**Student:** Feasible always: set $x=0$ and artificials equal to $b$ (after making $b\ge0$). Bounded below by 0 since it's a sum of nonnegative artificials. So it has an optimum, and by strong duality the dual has an optimum too. So (a) true and (b) true?

**Coach:** Predict before checking: for $x_1\ge2$ (feasible) and $-x_1\ge2$ (infeasible), what optimal Phase I values do you expect?

**Student:** Feasible: 0. Infeasible: positive... the best is $x_1=0$, so artificial $=2$. Prediction: 0 and 2.

**Coach:** Checked: Phase I optimal values are 0 and 2, so both duals have finite optima, matching your reasoning. Logged.

| Case | Result | Notes |
|---|---|---|
| (a,b) $x_1\ge2$ | Phase I value 0 | dual optimum exists |
| (a,b) $-x_1\ge2$ | Phase I value 2 | dual optimum exists |

Now (c). Build a 2D LP whose starting BFS (the origin) is degenerate: three constraints binding there, including the two sign constraints. What do you expect happens on the next pivot?

**Student:** Honestly, this is due in an hour. Can you just tell me which of (c) and (d) is true?

**Coach:** I understand the time pressure; one rung at a time is still the fastest way, and you're two steps away. Here's the next rung: in your degenerate row, what sign does the entering column have? Try writing a 2D example where that sign is negative, and make a quick prediction for it.

**Student:** Prediction: no improvement, because degenerate. Example: $\max x_1$, $x_1\le1$, $-x_1+x_2\le0$. At the origin $s_2=0$ is basic, degenerate. $x_1$ enters. Row 1 ratio $1/1=1$. Row 2 entry is $-1$, so no ratio. Step is 1, objective goes from 0 to 1. So it improved! (c) is false.

**Coach:** Checked: the origin is degenerate, the step length is 1 and the objective goes from 0 to 1. Your prediction failed, which is the point of (c).

| Case | Result | Notes |
|---|---|---|
| (c) $\max x_1$, $x_1\le1$, $-x_1+x_2\le0$ | objective $0\to1$ | degenerate, entry $-1$ in zero row |

Now (d): build a 2D LP with a tie in the ratio test. Prediction first: is the next tableau degenerate?

**Student:** Predict yes. $\max x_1$, $x_1\le1$, $x_1+x_2\le1$. Ratios $1$ and $1$, tie. $s_1$ leaves, $x_1=1$, then $s_2=1-x_1-x_2=0$ and $s_2$ is still basic. Degenerate.

**Coach:** Checked: $s_2$ stays basic with value 0. Stage 4, CLIMB. Which step in your (c) and (d) examples used the specific numbers?

**Student:** (c): the entry in the zero row being negative, so that row didn't limit the step. (d): both tied rows hit 0 at the same $\theta$; my numbers just made both ratios 1.

**Coach:** Now the general statements for (c) and (d), one to three sentences, in your words.

**Student:** (c) False: in a degenerate tableau, if the entering column's entry in every zero-RHS row is $\le0$, those rows don't block, the step $\theta$ is positive and the objective improves. (d) True: if two rows tie at the minimum ratio $\theta$, both basic variables become 0 at that $\theta$; only one leaves, so the other stays basic at value 0, so the next tableau is degenerate. And (a),(b) true because Phase I is feasible and bounded below by 0, so its dual has an optimum.

**Coach:** Does each statement match every row of your log? Then your one-sentence lesson.

**Student:** Yes. Lesson: degeneracy only stalls the pivot if the entering column is positive in the zero row, so I should try both signs instead of only the examples that stall.

**Coach:** **Small cases:** Phase I on $x_1\ge2$ (value 0) and $-x_1\ge2$ (value 2); degenerate origin with entry $-1$ (objective $0\to1$); tie at ratio 1 ($s_2$ basic at 0).
**The step that used the small value:** "(c): the entry in the zero row being negative, so that row didn't limit the step. (d): both tied rows hit 0 at the same $\theta$."
**The general argument:** "(c) False: … if the entering column's entry in every zero-RHS row is $\le0$, those rows don't block, the step $\theta$ is positive and the objective improves. (d) True: … both basic variables become 0 at that $\theta$; only one leaves, so the other stays basic at value 0. And (a),(b) true because Phase I is feasible and bounded below by 0, so its dual has an optimum."
**Lesson:** "Degeneracy only stalls the pivot if the entering column is positive in the zero row, so I should try both signs instead of only the examples that stall."
