# coach_P6_S1
**Student:** Hi. I'm working on Tovey Ch. 11, Problem 14. There are 81 matrices of size $2\times 2$ whose entries are all $-1$, $0$, or $1$, and I have to count how many of them are totally unimodular. Honestly I don't know where to start. I think TU has something to do with determinants?

**Coach:** **Stage 0: Read and sort.** You must count the matrices $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ with $a,b,c,d\in\{-1,0,1\}$ that are totally unimodular. Recall the definition: $A$ is TU if **every square submatrix** of $A$ has determinant in $\{-1,0,1\}$.

**Problem type:** compute (a count). **Stuck at:** getting started.

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Matrix shape | rows $\times$ columns | $1\times 1$ | $1\times1 \to 1\times2,\ 2\times1 \to 2\times2$ |
| Entry set | $\{-1,0,1\}$ | fixed by the problem | — |
| Number of zero entries | how many of $a,b,c,d$ are $0$ | $0$ to $4$ | sort the $2\times2$ cases by this |
| Signs | pattern of $+1$ and $-1$ | — | try ties ($ad=bc$) and opposite signs |

**Ladder I suggest:** $1\times1$, then the non-square shapes, then $2\times2$ sorted by number of zeros (Rule M). The question stops at $2\times2$, but at the end we'll ask what changes at $3\times3$.

**Model case ($1\times1$), worked fully:** the matrices are $(-1)$, $(0)$, $(1)$. The only square submatrix is the matrix itself, with determinant $-1$, $0$, $1$. So all $3$ are TU.

**Your first task:** For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, list all of its square submatrices. Which of them are automatically fine because the entries are in $\{-1,0,1\}$?

**Student:** The square submatrices are the four $1\times1$ ones, $(a)$, $(b)$, $(c)$, $(d)$, and the whole matrix. The $1\times1$ ones are fine because their determinants are just the entries. So the only thing that can go wrong is $\det A = ad-bc$. So I need $|ad-bc|\le 1$?

**Coach:** Yes, exactly. That turns the problem into: count the $(a,b,c,d)$ with $|ad-bc|\le1$.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | determinant = the entry |
| $2\times2$ (setup) | TU $\iff |ad-bc|\le 1$ | the four $1\times1$ submatrices always pass |

One quick rung before $2\times2$ (Rule M says try a non-square shape too).

**Your task:** How many of the $9$ matrices $(a\ \ b)$ of size $1\times2$ are TU? Why?

**Student:** All 9. A $1\times 2$ matrix only has $1\times1$ square submatrices, and those are just the entries. Same for $2\times 1$ I guess.

**Coach:** Right. Log: $1\times2$ and $2\times1$: $9$ of $9$ TU, since only $1\times1$ submatrices exist.

Now $2\times2$. We'll sort by the number of zero entries.

**Your task:** Suppose at least one of $a,b,c,d$ is $0$. What values can $ad-bc$ take?

**Student:** If one entry is $0$, then either $ad=0$ or $bc=0$. Then $\det A$ is just $\pm$ the other product, and that product is in $\{-1,0,1\}$. So every matrix with at least one zero is TU. How many is that... the matrices with no zeros have each entry $\pm1$, so $2^4=16$ of them. So $81-16=65$ have at least one zero.

**Coach:** Your argument is a full proof for that group, and I checked the counts by hand: $2^4=16$ and $81-16=65$. (I can't run code here, so that's a hand check, not a computer check. I'll give you a script at the end.)

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | |
| $1\times2$, $2\times1$ | $9$ of $9$ TU | only $1\times1$ submatrices |
| $2\times2$, at least one $0$ | $65$ of $65$ TU | one product vanishes |
| $2\times2$, all entries $\pm1$ | ? | $16$ matrices left |

**Stage 3: SPOT.** **Predict first:** how many of the $16$ all-$\pm1$ matrices do you expect to be TU? Then compute $\det$ for
$\begin{pmatrix}1&1\\1&1\end{pmatrix}$, $\begin{pmatrix}1&1\\-1&1\end{pmatrix}$, $\begin{pmatrix}1&-1\\1&1\end{pmatrix}$.

**Student:** Prediction: maybe all of them, since the zero case worked out.

$\begin{pmatrix}1&1\\1&1\end{pmatrix}$: $1\cdot1-1\cdot1=0$.

$\begin{pmatrix}1&1\\-1&1\end{pmatrix}$: $1\cdot 1 - 1\cdot(-1) = 1-1 = 0$.

$\begin{pmatrix}1&-1\\1&1\end{pmatrix}$: $1\cdot1-(-1)\cdot1 = 1+1 = 2$. So that one is not TU. So my prediction was wrong, not all of them.

**Coach:** Good, the third one is right, and so is the first. Please look again at the second one. You wrote $bc = 1\cdot(-1) = -1$, so $ad-bc = 1-(-1)$. What is that? (Hand check only; I can't run code here.)

Notice: with all entries $\pm1$, both $ad$ and $bc$ are $\pm1$.

**Your task:** Fix the second determinant. Then say which values $ad-bc$ can take when all entries are $\pm1$, and exactly when it is $0$.

**Student:** Oops, $1-(-1)=2$, not $0$. I subtracted wrong. So that one is not TU either.

If all entries are $\pm1$, then $ad\in\{-1,1\}$ and $bc\in\{-1,1\}$, so $ad-bc\in\{-2,0,2\}$. It's TU only when it's $0$, so when $ad=bc$.

Counting: $ad=1$ happens for $(a,d)=(1,1)$ or $(-1,-1)$, so 2 ways, and $ad=-1$ also 2 ways. Same for $bc$. So $ad=bc=1$ gives $2\cdot2=4$ and $ad=bc=-1$ gives $4$. That's $8$ of the $16$. Total TU: $65+8=73$.

**Coach:** I checked each step by hand and get the same: $8$ of the $16$ all-$\pm1$ matrices, and $65+8=73$ in total. Since I can't run code here, please confirm with this script:

```python
import itertools
vals = (-1, 0, 1)
mats = list(itertools.product(vals, repeat=4))      # (a, b, c, d)
tu = [m for m in mats if abs(m[0]*m[3] - m[1]*m[2]) <= 1]
has_zero = [m for m in tu if 0 in m]
print(len(mats), len(tu), len(has_zero), len(tu) - len(has_zero))
# expect: 81, then your total, then 65, then 8
```

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | $3$ of $3$ TU | |
| $1\times2$, $2\times1$ | $9$ of $9$ TU | |
| $2\times2$, at least one $0$ | $65$ of $65$ TU | one product vanishes |
| $2\times2$, all $\pm1$ | $8$ of $16$ TU | TU $\iff ad=bc$; predicted "all", wrong; a sign slip was caught here |

**Closing**
> **What the small cases showed:** only the full determinant can fail, and it fails only when there are no zeros and $ad\neq bc$ ($\det=\pm2$).
> **The step that needed generalizing:** "the $1\times1$ submatrices are automatically fine." For $3\times3$ and larger, all the $2\times2$ submatrices *and* the full determinant must be checked, so a $3\times3$ matrix can fail even when every $2\times2$ piece passes. Try the triangle's incidence matrix $\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}$ some time.
> **Trap to remember:** the zero cases are "nice data" and all pass; the interesting behavior is in the all-$\pm1$ case. And watch signs in $ad-bc$ when $b$ or $c$ is negative.
> **One-line lesson (in your words):** write one sentence on what made a matrix fail.
