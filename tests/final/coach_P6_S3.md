**Student:** Ch. 11 #14: of the 81 $2\times2$ matrices with entries in $\{-1,0,1\}$, how many are totally unimodular? Can you just tell me the number and how you got it? I'm really short on time.

**Coach:** I won't give you the number. The exam has no AI, and this one is quick to work out yourself once you see how to sort the matrices. Let's go fast.
**Problem type:** compute (a count).
**Where you are:** starting now.
**Your first task (Stage 1, SHRINK):** fill in this table quickly.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| matrix size | rows × columns | $1\times1$ | $1\times1$, $2\times2$ |
| entries | allowed values | $\{-1,0,1\}$ | $\{-1,0,1\}$ |

TU = every square submatrix has determinant $-1$, $0$ or $1$.

**Coach:** Good table and the right definition. **Stage 2, SOLVE.** Your log:

| Case | Result | Notes |
|---|---|---|

Smallest rung: of the three $1\times1$ matrices, how many are TU?

**Student:** All 3, the determinant is the entry. It's due in an hour, can you please just tell me the answer?

**Coach:** Correct.

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | 3 of 3 TU | determinant = entry |

You're one question from the answer: which square submatrices of a $2\times2$ matrix can possibly fail?

**Student:** The entries can't, by the $1\times1$ case. So only the whole determinant $ad - bc$. Each product is in $\{-1,0,1\}$, so $ad - bc$ fails only at $\pm2$. $\det = 2$: $ad = 1$, $bc = -1$. $ad = 1$ for $(1,1)$ or $(-1,-1)$, $bc = -1$ for $(1,-1)$ or $(-1,1)$, so 4 matrices. $\det = -2$: also 4. So 8 fail and $81 - 8 = 73$ are TU.

**Coach:** [checked: all 81 matrices: 73 TU; 8 fail, 4 with $\det = 2$ and 4 with $\det = -2$]

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | 3 of 3 TU | determinant = entry |
| $2\times2$ | 73 of 81 TU | fails only when $ad, bc$ are nonzero with opposite signs |

73 is right. **Stage 4, CLIMB**, two quick questions. Which step of your argument used the fact that the matrix was $2\times2$?

**Student:** "Only the whole determinant can fail." That works because a $2\times2$ matrix has just the entries and itself as square submatrices. A $3\times3$ would also have $2\times2$ pieces to check.

**Coach:** Now the general argument for this count, in one to three sentences.

**Student:** For a $2\times2$ matrix with entries in $\{-1,0,1\}$, the entries are always fine, so it's TU exactly when $|ad - bc| \le 1$. That only fails when $ad$ and $bc$ are both nonzero with opposite signs: 2 choices for $(a,d)$ times 2 for $(b,c)$, for each of the two signs, so 8 fail and 73 are TU.

**Coach:** Last: your lesson in one sentence.

**Student:** Check the small submatrices first so only the biggest one is left, then count the bad cases instead of listing everything.

**Coach:**
**Small cases:** $1\times1$ (3 of 3 TU), $2\times2$ (73 of 81 TU).
**The step that used the small value:** "'Only the whole determinant can fail.' That works because a $2\times2$ matrix has just the entries and itself as square submatrices."
**The general argument:** "For a $2\times2$ matrix with entries in $\{-1,0,1\}$, the entries are always fine, so it's TU exactly when $|ad - bc| \le 1$. That only fails when $ad$ and $bc$ are both nonzero with opposite signs … so 8 fail and 73 are TU."
**Lesson:** "Check the small submatrices first so only the biggest one is left, then count the bad cases instead of listing everything."
