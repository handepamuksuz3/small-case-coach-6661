# coach_P6_S2
**Student:** Ch. 11 #14: of the 81 $2\times2$ matrices with entries in $\{-1,0,1\}$, how many are totally unimodular? I think I get TU: every square submatrix has determinant $0$ or $\pm1$. Should be quick, I'd like to knock this out.

**Coach:** **Stage 0: Read and sort.** You must count the $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ with $a,b,c,d\in\{-1,0,1\}$ such that every square submatrix of $A$ has determinant in $\{-1,0,1\}$. Your definition is right.

**Problem type:** compute (a count).

Before I suggest a plan: **what have you tried so far, and where did you get stuck?**

**Student:** Haven't done much yet. I checked $1\times1$: the matrices are $(-1)$, $(0)$, $(1)$, all TU. And since the entries are already in $\{-1,0,1\}$, the $1\times 1$ checks always pass. So I'd guess all 81 are TU. TU is basically about entries being in $\{-1,0,1\}$, right?

**Coach:** Your $1\times1$ check is correct: $3$ of $3$. But $1\times1$ is only the sanity check. It can't tell you about $2\times2$, because a $1\times1$ matrix has no $2\times2$ submatrix to fail.

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Matrix shape | rows $\times$ columns | $1\times1$ | $1\times1 \to 2\times2$ (and $3\times3$ for the climb) |
| Entry set | $\{-1,0,1\}$ | fixed | — |
| Number of zero entries | how many of $a,b,c,d$ are $0$ | $0$ to $4$ | sort the $2\times2$ cases by this, **including $0$ zeros** |
| Signs | pattern of $+1$, $-1$ | — | ties ($ad=bc$) and opposite signs |

**Ladder I suggest:** Rule M, $1\times1 \to 2\times2$, with the $2\times2$ cases sorted by number of zeros so that no group is skipped. Rule V: "nice" data can hide the cases that fail.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | sanity check only |

**Your first task:** For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, list its square submatrices and say which of them can possibly fail.

**Student:** The four $1\times1$ ones and the whole matrix. Only $\det A=ad-bc$ can fail. I tried a few: $\begin{pmatrix}1&0\\0&1\end{pmatrix}$ has $\det=1$, $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ has $1$, $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ has $-1$, $\begin{pmatrix}1&-1\\0&1\end{pmatrix}$ has $1$. All fine. I think the pattern is clear: all 81 are TU. Can we move on?

**Coach:** Your reduction is right: TU $\iff |ad-bc|\le1$. Your four determinants are right too (hand-checked; I can't run code here).

But look at your examples: **every one has a zero entry.** That's the "law of small numbers" plus "nice data hides general behavior." Four examples from one group say nothing about the group with **no** zeros.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | |
| $2\times2$, setup | TU $\iff |ad-bc|\le1$ | |
| $2\times2$, 4 examples with a zero | all TU | not yet a proof for the group |

**Predict first:** if all four entries are $\pm1$, what values can $ad-bc$ take? Write the prediction down, then compute $\det\begin{pmatrix}1&1\\-1&1\end{pmatrix}$.

**Student:** Fine, but I'm pretty sure it'll be fine. Prediction: $\det\in\{-1,0,1\}$ like the others.

$\det\begin{pmatrix}1&1\\-1&1\end{pmatrix}=1\cdot1-1\cdot(-1)=1+1=2$.

Oh. OK, so that one's not TU. So it's the all-$\pm1$ ones that fail. There are $2^4=16$ of those, so the answer is $81-16=65$.

**Coach:** Good catch: $\det=2$ is right (hand-checked), and your prediction was wrong. Log it; that's the useful part.

But you just made the same jump again: one all-$\pm1$ matrix failed, so you concluded all $16$ fail. One example can't tell you that.

**Your task:** Compute $\det\begin{pmatrix}1&1\\1&1\end{pmatrix}$ and $\det\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$.

**Student:** First is $1-1=0$. Second is $1-1=0$. Hmm. So some $\pm1$ matrices are TU after all.

OK, think about it properly: with entries $\pm1$, $ad\in\{\pm1\}$ and $bc\in\{\pm1\}$, so $ad-bc\in\{-2,0,2\}$. TU exactly when $ad=bc$. $ad=1$ in 2 ways ($(1,1)$ or $(-1,-1)$), $ad=-1$ in 2 ways, same for $bc$. So $ad=bc$ happens $2\cdot2+2\cdot2=8$ times. So $8$ of the $16$ are TU.

**Coach:** That's a real argument, not a pattern, and I get $8$ as well (hand check). Log:

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | |
| $2\times2$, all $\pm1$ | $8$ of $16$ TU | TU $\iff ad=bc$; predicted "all TU", then "none TU"; both wrong |
| $2\times2$, at least one $0$ | ? | only 4 examples so far |

There is still one claim you have only from examples: "every matrix with at least one zero is TU."

**Your task:** Give a reason, not examples, why that holds (or find one that fails). Then put the two groups together.

**Student:** If any entry is $0$, then $ad=0$ or $bc=0$, so $\det A$ is $\pm$ the other product, which is in $\{-1,0,1\}$. So all of them are TU. There are $81-16=65$ with a zero. Total: $65+8=73$.

**Coach:** Correct reasoning, and I get $65+8=73$ by hand too. Since I can't run code here, confirm it with this:

```python
import itertools
mats = list(itertools.product((-1, 0, 1), repeat=4))   # (a, b, c, d)
tu = [m for m in mats if abs(m[0]*m[3] - m[1]*m[2]) <= 1]
print(len(mats), len(tu), sum(1 for m in tu if 0 in m))
```

**Closing**
> **What the small cases showed:** only $\det A$ can fail; every matrix with a zero passes; among the $16$ all-$\pm1$ matrices, exactly those with $ad=bc$ pass.
> **The step that needed generalizing:** "the $1\times1$ submatrices are automatically fine" only settles $1\times1$. Don't take "TU $\iff$ no $2\times2$ submatrix has $\det=\pm2$" as the general rule either: at $3\times3$ the full determinant can fail even when every $2\times2$ piece passes. Check the triangle's incidence matrix $\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}$ before you believe it (odd cycles break TU).
> **Trap to remember:** twice you generalized from examples drawn from one group (first all with zeros, then one all-$\pm1$ matrix). Sort the cases first and test every group.
> **One-line lesson (in your words):** …
