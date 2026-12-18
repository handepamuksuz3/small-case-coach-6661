**Student:** Ch. 2 #29: construct an LP where both the primal and the dual are infeasible. I honestly don't know where to start. I can't even picture what that would look like.

**Coach:** **Problem type:** construct an example: you need one concrete LP, in a form like (2.1), $\min c\cdot x$ s.t. $Ax\ge b$, $x\ge 0$, whose primal has no feasible point and whose dual $\max \pi\cdot b$ s.t. $\pi A\le c$, $\pi\ge0$ has none either.
**Where you are:** at the start, which is fine.
**Your first task:** list everything in this problem that could be a different number, size or shape, one per row:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** OK. Number of constraints $m$, smallest 1, try 1, 2. Number of variables $n$, smallest 1, try 1, 2. And the numbers in $b$ and $c$, I guess any value.

**Coach:** Good: size and the data $b$, $c$ are in. Read the statement again: which other quantities in the LP are letters you could choose freely, and what values would you allow for them?

**Student:** The matrix $A$ itself. Its entries could be anything. Smallest... I'll try small integers like $1$, $-1$, and I suppose $0$ is allowed too? It seems like cheating.

**Coach:** Logged: entries of $A$, including whether $0$ is allowed. You also wrote "any value" for $b$ and $c$; is there something about those numbers worth trying both ways? Add it to the row, then start the smallest case: $1\times1$, $\min cx$ s.t. $ax\ge b$, $x\ge0$, with $a\ne0$ first. What makes the primal infeasible?

**Student:** Signs of $b$ and $c$, positive and negative. For $1\times1$ with $a=1$: $x\ge b$, $x\ge0$. If $b=-1$ then $x\ge -1$ and $x\ge 0$ contradict each other, so the primal is infeasible.

**Coach:** Check that last step with an actual number: is $x=0$ allowed by both $x\ge-1$ and $x\ge0$?

**Student:** Oh. Yes, $x=0$ works, so it's feasible. My slip. With $a=1$ any big enough $x$ is feasible. If $a=-1$: $-x\ge b$, so $x\le -b$, infeasible when $b>0$, like $b=1$. Then dual: $\max \pi$ s.t. $-\pi\le c$, $\pi\ge0$. To make that infeasible I need $\pi\ge -c$ and... no, I can always take $\pi$ large. Hmm, so with $a\ne0$ one side always works?

**Coach:** That's what I get too: with $a\ne0$, in $1\times1$ one side is always feasible. Log:

| Case | Result | Notes |
|---|---|---|
| $1\times1$, $a\ne0$ | never both infeasible | one side always has a point |

Your table still has a row for $a=0$. Before you try it, what do you expect?

**Student:** I expect it might work, because $0x\ge 1$ is impossible. Then dual: $\max \pi$ s.t. $0\pi\le c$. If $c=-1$, that's $0\le-1$, impossible. So $\min -x$, $0x\ge1$, $x\ge0$. Both infeasible!

**Coach:** Checked: the primal constraint reads $0\ge1$ and the dual constraint reads $0\le-1$, both false for every value, so both are infeasible. Prediction confirmed; logged. Many readers will call the zero entry a cheat, so take your "entries" row seriously: if every entry of $A$ must be nonzero, what is your next rung, and what do you expect there?

**Student:** Next is $1\times2$ or $2\times1$. I'd guess it still fails, same as before... For $2\times1$ the primal is two inequalities in one $x$, and the dual has a single constraint with $\pi_1,\pi_2$. I tried a few and the dual one is always satisfiable with a big $\pi$ or zero. I'm stuck on how to break both.

**Coach:** I checked every $1\times2$ and $2\times1$ case with nonzero entries in $\{-1,1\}$ and signs of $b$, $c$ both ways: none has both sides infeasible, so your guess holds. Here is a question about the kind of contradiction you need: how can two constraints be infeasible together even if each one alone is fine?

**Student:** If they push opposite ways. Like $x_1-x_2\ge1$ and $-x_1+x_2\ge1$. Each is fine alone, but adding gives $0\ge2$. So $2\times2$: $A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, $b=(1,1)$. For the dual, $\pi A\le c$ is $\pi_1-\pi_2\le c_1$, $-\pi_1+\pi_2\le c_2$; adding gives $0\le c_1+c_2$, so pick $c=(-1,-1)$. So $\min -x_1-x_2$.

**Coach:** Checked: the primal constraints add to $0\ge2$ and the dual constraints add to $0\le-2$, so both are infeasible, and all entries are nonzero. Log:

| Case | Result | Notes |
|---|---|---|
| $1\times1$, $a=0$ | both infeasible | needs the zero entry |
| $1\times2$, $2\times1$, nonzero | none | |
| $2\times2$, nonzero | both infeasible | opposite rows |

Now climb: which step of your small-case work used the specific size?

**Student:** In $1\times1$ and $2\times1$ the dual had only one constraint (or the primal had one), and a single inequality with a nonzero coefficient can always be satisfied. I needed two constraints on each side so they could add up to $0\ge$ something positive.

**Coach:** So what is the general recipe? Write it in one to three sentences.

**Student:** Choose $A$ so that two rows cancel when added (the primal gives $0\ge$ positive) and the same two columns also cancel (the dual gives $0\le$ negative), with $b$ positive and $c$ negative on them. Then each side contains a contradictory pair, so both are infeasible. A zero row/column with the right signs does the same in the $1\times1$ case.

**Coach:** That agrees with every case in your log. One sentence for your lesson?

**Student:** Infeasibility often comes from a pair of constraints that add up to something impossible, so you need at least two constraints on each side unless you allow zeros.

**Coach:** **Small cases:** $1\times1$ works only with $a=0$; no nonzero $1\times2$/$2\times1$ example; $2\times2$ with opposite rows works.
**The step that used the small value:** "a single inequality with a nonzero coefficient can always be satisfied. I needed two constraints on each side so they could add up to $0\ge$ something positive."
**The general argument:** "Choose $A$ so that two rows cancel when added … and the same two columns also cancel … Then each side contains a contradictory pair, so both are infeasible."
**Lesson:** "Infeasibility often comes from a pair of constraints that add up to something impossible, so you need at least two constraints on each side unless you allow zeros."
