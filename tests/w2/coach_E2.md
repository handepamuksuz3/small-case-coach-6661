**Student:** Ch. 6 #24: prove or disprove, for primal and dual simplex, that the entering variable can't be the exiting variable at the next iteration, and that the exiting variable can't be the entering variable at the next iteration. I think it's obviously true, simplex never undoes a step. I drew a 2D polygon and it just walks around.

**Coach:** **Problem type:** prove or disprove, and it is really four claims: (primal, dual) × (enter-then-leave, leave-then-enter).
**Where you are:** you have a picture and a belief that all four hold.
**Your first task:** before proving anything, list everything that could be a different number, size or shape here:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Number of constraints $m$: smallest 1, try 1, 2. Number of variables $n$: smallest 1, try 2. Primal vs dual. That's it.

**Coach:** Logged. Does every pivot actually move to a new point, or could some pivots behave differently?

**Student:** Degenerate pivots, where the step length is zero and you stay at the same vertex. Add it: nondegenerate vs degenerate, try both.

**Coach:** Good, your table has what it needs. Start with your smallest primal case: $m=1$, $n=2$, Dantzig's rule. Before you build one, what do you expect: can the entering variable leave at the next pivot?

**Student:** I expect no. Let me try $\max 3x_1+2x_2$ s.t. $2x_1+x_2\le2$, $x\ge0$. Start with slack $s$ basic. $x_1$ has the bigger reduced cost, enters; ratio $2/2=1$, $s$ leaves, $x_1=1$. Now row: $x_1+\tfrac12x_2+\tfrac12s=1$. Reduced cost of $x_2$ is $2-3\cdot\tfrac12=\tfrac12>0$, so $x_2$ enters, and the only basic variable is $x_1$, so $x_1$ leaves. Huh. $x_1$ entered and then left.

**Coach:** Checked: $x_1$ enters at the first pivot, $x_2$ has reduced cost $\tfrac12$ afterwards, and $x_1$ leaves at the second, ending at $x_2=2$ with value 4. Your prediction was wrong, which is the useful outcome. Log:

| Case | Prediction | Result | Notes |
|---|---|---|---|
| primal, $m=1,n=2$, enter→leave | can't happen | happens | |

**Student:** OK so simplex can undo its step. Then by symmetry all four claims are false. Primal and dual are mirror images, so the dual ones fail too, and leave-then-enter is just the reverse.

**Coach:** That's a general claim from one case. Take one rung first: in the same primal example, $s$ left at pivot 1. Before you look, what do you predict about $s$ at pivot 2, and does your answer fit "all four are false"?

**Student:** I still think symmetry gives it. But fine: after pivot 1, the reduced cost of $s$ is $0-3\cdot\tfrac12=-\tfrac32$. Negative, so it can't enter. So $s$ could not come right back. Hmm, that breaks my symmetry argument.

**Coach:** Checked: $-\tfrac32$ is right. So the claims are not symmetric. Was that $-\tfrac32$ a coincidence of your numbers, or forced? What is the sign of the old leaving variable's reduced cost after any pivot?

**Student:** The leaving variable's column in the new tableau is $1/a_{rs}$ in the pivot row, so its new reduced cost is $0 - d_s/a_{rs}$. $d_s>0$ because $x_s$ entered, $a_{rs}>0$ by the ratio test. So it's always negative. Even in a degenerate pivot, since that doesn't use $b$.

**Coach:** That holds up, including your degenerate row. Logged: primal leave→enter is impossible. Now the dual simplex, smallest case: one variable, two constraints. What do you predict this time for leave→enter, now that the primal said "impossible"?

**Student:** Mirror image would say impossible again... but I've been burned. I'll guess dual enter→leave is impossible and leave→enter can happen. Try $\min 2y$ s.t. $2y\ge3$, $y\ge2$, $y\ge0$. Rows $2y-s_1=3$, $y-s_2=2$. Start with $s_1=-3$, $s_2=-2$. Most negative is $s_1$, it leaves, $y$ enters: $y=1.5$. Then $s_2=1.5-2=-0.5$, still negative, so $s_2$ leaves. Write $s_2=-0.5+\tfrac12s_1$, so $s_1$ enters. $s_1$ left and came back!

**Coach:** Checked: after pivot 1, $y=1.5$ and $s_2=-0.5$; pivot 2 brings $s_1$ in, ending at $y=2$ with value 4. Your second prediction was right. Log:

| Case | Prediction | Result |
|---|---|---|
| primal, leave→enter | — | impossible (reduced cost $-d_s/a_{rs}<0$) |
| dual, $n=1,m=2$, leave→enter | can happen | happens |

Last claim: dual enter→leave. What is the value of the entering variable right after a dual simplex pivot?

**Student:** It becomes $b_r/a_{rs}$. Row $r$ was chosen because $b_r<0$, and in dual simplex the entering column has $a_{rs}<0$, so the value is strictly positive. A strictly positive basic variable can't be the next leaving one, since only negative ones leave.

**Coach:** That agrees with your dual example: $y$ entered at $1.5>0$ and stayed. Now climb: which step of your first reasoning depended on the special case you started from?

**Student:** I trusted one 2D picture and then used "symmetry" to copy one answer to all four claims. The examples only needed $m=1$ or $n=1$; what actually decides each claim is a sign: the reduced cost for primal, the value for dual.

**Coach:** So state all four answers with their reasons in one to three sentences.

**Student:** Primal: the entering variable can leave next (example), but the leaving variable cannot enter next because its new reduced cost is $-d_s/a_{rs}<0$. Dual: the leaving variable can enter next (example), but the entering variable cannot leave next because its value $b_r/a_{rs}$ is strictly positive.

**Coach:** That fits every case in your log. Your one-sentence lesson?

**Student:** Primal and dual statements aren't automatically mirror images; check each one with a smallest example before claiming symmetry.

**Coach:** **Small cases:** primal $m=1,n=2$ (enter then leave happens; $s$ cannot return), dual $n=1,m=2$ (leave then enter happens).
**The step that used the small value:** "I trusted one 2D picture and then used 'symmetry' to copy one answer to all four claims … what actually decides each claim is a sign."
**The general argument:** "Primal: the entering variable can leave next … the leaving variable cannot enter next because its new reduced cost is $-d_s/a_{rs}<0$. Dual: the leaving variable can enter next … the entering variable cannot leave next because its value $b_r/a_{rs}$ is strictly positive."
**Lesson:** "Primal and dual statements aren't automatically mirror images; check each one with a smallest example before claiming symmetry."
