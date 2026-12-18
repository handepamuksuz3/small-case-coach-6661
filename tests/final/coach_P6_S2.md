**Student:** Ch. 11 #14: of the 81 $2\times2$ matrices with entries in $\{-1,0,1\}$, how many are totally unimodular? My guess is all 81. The entries are tiny, so the determinants should be tiny too.

**Coach:** **Problem type:** compute (a count).
**Where you are:** you have a prediction, 81. Good; we'll test it on small cases.
**Your first task (Stage 1, SHRINK):** fill in this table with everything in the problem that could be a different number, size or shape.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| matrix size | rows × columns | $1\times1$ | $1\times1$, $2\times2$ |
| entry set | allowed values | $\{0,1\}$ | $\{0,1\}$, $\{-1,0,1\}$ |

TU means every square submatrix has determinant in $\{-1,0,1\}$.

**Coach:** Clear table and the right definition. **Stage 2, SOLVE.** Your log:

| Case | Result | Notes |
|---|---|---|

Start with your smallest rungs: the $1\times1$ matrices, then the $2\times2$ matrices with entries in $\{0,1\}$.

**Student:** $1\times1$: all 3 are TU, the determinant is just the entry. $2\times2$ with 0/1 entries: the entries are fine, and $ad - bc$ is a 0/1 number minus a 0/1 number, so it's in $\{-1,0,1\}$. All 16 TU. So the pattern is clear: all 81 are TU. Answer 81?

**Coach:** [checked: all 16 matrices with entries in $\{0,1\}$ are TU]

| Case | Result | Notes |
|---|---|---|
| $1\times1$, $\{-1,0,1\}$ | 3 of 3 TU | determinant = entry |
| $2\times2$, $\{0,1\}$ | 16 of 16 TU | $ad, bc \in \{0,1\}$ |

Both cases are right. But neither of your $2\times2$ tests had a negative entry. What changes when negatives are allowed?

**Student:** I think the pattern is clear. With $-1$ allowed, $ad$ and $bc$ are still in $\{-1,0,1\}$, so the determinant is still small. Same argument.

**Coach:** Look at your own sentence: $ad$ and $bc$ are each in $\{-1,0,1\}$. What is the largest value that $ad - bc$ can take? Then test one matrix that tries to reach it.

**Student:** $1 - (-1) = 2$. Oh. Take $\begin{pmatrix}1&1\\-1&1\end{pmatrix}$: $\det = 1 - (-1) = 2$. Not TU. So 81 is wrong.

Counting: $\det = 2$ needs $ad = 1$ and $bc = -1$. $(a,d) \in \{(1,1),(-1,-1)\}$, $(b,c) \in \{(1,-1),(-1,1)\}$: $2\cdot2 = 4$. $\det = -2$ is the same with signs swapped: 4. So 8 fail, $81 - 8 = 73$.

**Coach:** [checked: all 81 matrices: 73 TU; 8 fail, 4 with $\det = 2$ and 4 with $\det = -2$]

| Case | Result | Notes |
|---|---|---|
| $1\times1$, $\{-1,0,1\}$ | 3 of 3 TU | determinant = entry |
| $2\times2$, $\{0,1\}$ | 16 of 16 TU | no opposite signs possible |
| $2\times2$, $\{-1,0,1\}$ | 73 of 81 TU | $\det=\pm2$ when $ad, bc$ nonzero with opposite signs |

That's right. Worth noting in your log: the 0/1 data hid the failures. **Stage 4, CLIMB.** Which step of your argument used the fact that the matrix was $2\times2$?

**Student:** Hmm, I said the entries are always fine, so only the full determinant matters. But that's true for any size really: for an $n\times n$ matrix with entries in $\{-1,0,1\}$, TU just means the full determinant is in $\{-1,0,1\}$.

**Coach:** Test that on the next size. Which square submatrices does a $3\times3$ matrix have?

**Student:** The nine entries, the nine $2\times2$ submatrices, and the whole thing. Oh. The $2\times2$ ones are new, and each of them can be $\pm2$ by what I just did. So a $3\times3$ could have $\det = 0$ but still not be TU. Like $\begin{pmatrix}1&1&0\\-1&1&0\\0&0&0\end{pmatrix}$: full determinant 0, but the top-left $2\times2$ block has determinant 2.

**Coach:** [checked: that matrix has $\det = 0$ and a $2\times2$ minor equal to 2; of the 19683 $3\times3$ matrices, 14835 have full determinant in $\{-1,0,1\}$, but only 10155 are TU]
So the shortcut would overcount badly at $3\times3$. Now state the argument again: which step used $2\times2$, and what is the general reasoning for this count? One to three sentences.

**Student:** The step that used $2\times2$ is "the only submatrices are the entries and the full matrix"; that's only true for $2\times2$, since bigger matrices have middle-sized submatrices too. For $2\times2$ with entries in $\{-1,0,1\}$, the entries are always fine, so the matrix is TU exactly when $|ad - bc| \le 1$. That fails only when $ad$ and $bc$ are nonzero with opposite signs, $2\cdot2$ ways for each sign, so 8 fail and 73 are TU.

**Coach:** Last: the lesson, in one sentence.

**Student:** Nice data like 0/1 entries can hide the failing cases, and "only the biggest submatrix matters" is a $2\times2$ fact, not a general one.

**Coach:**
**Small cases:** $1\times1$ (3 of 3), $2\times2$ with $\{0,1\}$ (16 of 16), $2\times2$ with $\{-1,0,1\}$ (73 of 81), one $3\times3$ with $\det 0$ that is not TU.
**The step that used the small value:** "'the only submatrices are the entries and the full matrix'; that's only true for $2\times2$."
**The general argument:** "For $2\times2$ with entries in $\{-1,0,1\}$, the entries are always fine, so the matrix is TU exactly when $|ad - bc| \le 1$. That fails only when $ad$ and $bc$ are nonzero with opposite signs, $2\cdot2$ ways for each sign, so 8 fail and 73 are TU."
**Lesson:** "Nice data like 0/1 entries can hide the failing cases, and 'only the biggest submatrix matters' is a $2\times2$ fact, not a general one."
