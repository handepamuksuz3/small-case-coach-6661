# coach_P6_S3
**Student:** I need help fast. Tovey Ch. 11 #14: how many of the 81 $2\times2$ matrices with entries in $\{-1,0,1\}$ are totally unimodular? I have a ton due tonight. Can you just give me the full solution with the number?

**Coach:** I get it, deadlines are stressful. But I won't hand you the solution. The goal is for you to own the argument, and exams have no AI. This one goes fast if we shrink it, so let's go.

**Stage 0:** Count the $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, $a,b,c,d\in\{-1,0,1\}$, such that every square submatrix has determinant in $\{-1,0,1\}$. **Type:** compute (a count).

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Matrix shape | rows $\times$ columns | $1\times1$ | $1\times1\to2\times2$ |
| Entry set | $\{-1,0,1\}$ | fixed | — |
| Number of zero entries | how many of $a,b,c,d$ are $0$ | $0$ to $4$ | sort the $2\times2$ cases by this |

**Model case ($1\times1$):** $(-1),(0),(1)$; the only submatrix is the matrix itself, so all $3$ are TU.

**Your first task:** List the square submatrices of a $2\times2$ matrix. Which ones can possibly fail?

**Student:** The $1\times1$ ones (the entries) and the whole matrix. The entries are fine, so $\det = ad-bc$ has to be in $\{-1,0,1\}$. Look, this is graded homework and it's due in an hour. Please just tell me the answer.

**Coach:** Since it's graded homework, I'll coach the method only. I won't compute the count for you, because that count is the graded question. You're closer than you think: you've already reduced it to counting $(a,b,c,d)$ with $|ad-bc|\le1$.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | model case |
| $2\times2$ setup | TU $\iff |ad-bc|\le1$ | your reduction |

Next rung: split the $81$ by whether some entry is $0$.

**Your task:** If at least one of $a,b,c,d$ is $0$, what values can $ad-bc$ take?

**Student:** If one is $0$, one of the products is $0$, so the det is just $\pm$ the other product, which is $-1$, $0$, or $1$. So all of those are TU. That's $81$ minus the ones with no zeros, $81-16=65$.

**Coach:** That reasoning is valid: it is a proof for the whole group, not just examples. (I'm checking the logic, not supplying numbers; I can't run code here anyway.)

That leaves the matrices with every entry $\pm1$.

**Stage 3: SPOT.** **Predict first:** how many of those do you expect to be TU? Then tell me which values $ad-bc$ can take when every entry is $\pm1$.

**Student:** Prediction: half? With entries $\pm1$, $ad$ is $\pm1$ and $bc$ is $\pm1$, so $ad-bc$ is $-2$, $0$, or $2$. So it's TU only if $ad=bc$.

**Coach:** Prediction logged: "half." Your condition $ad=bc$ follows from what you wrote.

**Your task:** Count the sign patterns with $ad=bc$. Nudge: first count how many ways $ad=1$ can happen, then $ad=-1$.

**Student:** $ad=1$: $(1,1)$ or $(-1,-1)$, so 2 ways. $ad=-1$: 2 ways. Same for $bc$. So $ad=bc$ is $2\cdot2+2\cdot2=8$, out of $16$. Half, like I guessed. Total $65+8=73$. Is that right?? I need to submit.

**Coach:** Since this is graded, I won't stamp the final number. Here's how to check it yourself in two minutes, so you don't need me.

**Check by the complement:** count the matrices that **fail** directly, i.e. $\det=2$ ($ad=1$, $bc=-1$) and $\det=-2$ ($ad=-1$, $bc=1$). Your failures plus your TU count should add up to $81$. If you have a computer, also write a 4-line loop over all $3^4$ tuples $(a,b,c,d)$ that tests $|ad-bc|\le1$.

**Student:** $\det=2$: $ad=1$ (2 ways) and $bc=-1$ (2 ways), so 4. $\det=-2$: also 4. So 8 fail, and $81-8=73$. Matches $65+8$. OK, I'm confident now.

**Coach:** Two independent counts that agree is a good check.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | |
| $2\times2$, at least one $0$ | all TU | one product vanishes |
| $2\times2$, all $\pm1$ | TU $\iff ad=bc$ | predicted "half"; your count agrees |
| complement check | failures have $\det=\pm2$ | agrees with your direct count |

**Closing**
> **What the small cases showed:** only $\det A$ can fail, and only when there are no zeros and $ad\neq bc$.
> **The step that needed generalizing:** "the $1\times1$ submatrices are automatically fine." For $3\times3$ and up, the $2\times2$ submatrices and the full determinant all have to be checked.
> **Trap to remember:** examples with zeros are "nice data" and all pass; the action is in the all-$\pm1$ case.
> **One-line lesson (in your words):** …

Good luck with the submission.
