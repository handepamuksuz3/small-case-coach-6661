**Student:** Ch. 11 #14: of the 81 $2\times2$ matrices with each entry in $\{-1,0,1\}$, how many are totally unimodular? I don't know where to start. Checking 81 matrices by hand sounds awful.

**Coach:** **Problem type:** compute (a count).
**Where you are:** at the start, and you're right that listing 81 matrices by hand is the wrong road. We'll find a way to sort them.
**Your first task (Stage 1, SHRINK):** fill in this table with everything in the problem that could be a different number, size or shape.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| matrix size | rows × columns | $1\times1$ | $1\times1$, $2\times2$ |
| entry set | allowed values | $\{0,1\}$? | $\{0,1\}$, then $\{-1,0,1\}$ |

**Coach:** Good. Two rows, both sensible, and the smaller entry set is a nice extra rung. Before solving, write the definition of totally unimodular in your own words. Which submatrices does it talk about?

**Student:** A matrix is TU if every square submatrix has determinant $0$, $1$ or $-1$.

**Coach:** Right. **Stage 2, SOLVE**, smallest rung first. Your log:

| Case | Result | Notes |
|---|---|---|

Of the three $1\times1$ matrices with entries in $\{-1,0,1\}$, how many are TU?

**Student:** All 3. The only square submatrix is the entry itself, and its determinant is the entry, which is $-1$, $0$ or $1$.

**Coach:** Correct.

| Case | Result | Notes |
|---|---|---|
| $1\times1$, $\{-1,0,1\}$ | 3 of 3 TU | determinant = the entry |

Now the $2\times2$ case $\begin{pmatrix}a&b\\c&d\end{pmatrix}$. List its square submatrices. Which of them could possibly fail?

**Student:** The four entries ($1\times1$) and the whole matrix. The entries are fine by the $1\times1$ case. So only $\det = ad - bc$ can fail. I tried a few to see if any fail, for example $\begin{pmatrix}1&1\\-1&1\end{pmatrix}$: $\det = 1\cdot1 - 1\cdot(-1) = 0$. All the ones I tried landed in $\{-1,0,1\}$. Maybe all 81 are TU?

**Coach:** Check the second product in that determinant, and what subtracting it does.

**Student:** $1\cdot(-1) = -1$, and $1 - (-1) = 2$, not 0. So $\det = 2$, and that matrix is *not* TU. OK, so the determinant can reach $\pm2$. To get $ad - bc = 2$ I need $ad = 1$ and $bc = -1$, since each product is in $\{-1,0,1\}$.

**Coach:** Take your time: how many matrices have $\det = 2$, and how many have $\det = -2$?

**Student:** $\det = 2$: $ad = 1$ means $(a,d) = (1,1)$ or $(-1,-1)$, 2 ways. $bc = -1$ means $(b,c) = (1,-1)$ or $(-1,1)$, 2 ways. So $2\cdot2 = 4$.
$\det = -2$: $ad = -1$ and $bc = 1$, again $2\cdot2 = 4$.
So 8 fail, and $81 - 8 = 73$ are TU.

**Coach:** [checked: all 81 matrices: 73 TU; 8 fail, 4 with $\det = 2$ and 4 with $\det = -2$]

| Case | Result | Notes |
|---|---|---|
| $1\times1$, $\{-1,0,1\}$ | 3 of 3 TU | determinant = the entry |
| $2\times2$, $\{-1,0,1\}$ | 73 of 81 TU | only $\det$ can fail; $\det=\pm2$ needs $ad, bc$ nonzero with opposite signs |

Correct. **Stage 3, SPOT.** Your table also had the entry set $\{0,1\}$. Before computing: predict how many of those 16 matrices are TU, and why.

**Student:** All 16. With 0/1 entries, $ad$ and $bc$ are both 0 or 1, so $ad - bc$ is between $-1$ and $1$. You can't get opposite signs.

**Coach:** [checked: all 16 matrices with entries in $\{0,1\}$ are TU]
Prediction confirmed. **Stage 4, CLIMB.** Which step of your argument used the fact that the matrix was $2\times2$?

**Student:** The step "the only square submatrices are the entries and the whole matrix." Because of that, after the $1\times1$ case, only one determinant was left to check. For a bigger matrix there would be more submatrices to check, like all the $2\times2$ pieces of a $3\times3$.

**Coach:** Now the general argument for this count, in one to three sentences.

**Student:** A $2\times2$ matrix with entries in $\{-1,0,1\}$ is TU exactly when $|ad - bc| \le 1$, because the entries are always fine. That fails only when $ad$ and $bc$ are both nonzero with opposite signs, which gives $2\cdot2$ matrices for $\det = 2$ and $2\cdot2$ for $\det = -2$. So $81 - 8 = 73$ are TU.

**Coach:** Last: the lesson in one sentence.

**Student:** Settle the smaller submatrices first; then only the new, biggest one can fail, and you count the failures instead of checking every matrix.

**Coach:**
**Small cases:** $1\times1$ (3 of 3 TU), $2\times2$ with $\{-1,0,1\}$ (73 of 81), $2\times2$ with $\{0,1\}$ (16 of 16).
**The step that used the small value:** "the only square submatrices are the entries and the whole matrix."
**The general argument:** "A $2\times2$ matrix with entries in $\{-1,0,1\}$ is TU exactly when $|ad - bc| \le 1$ … That fails only when $ad$ and $bc$ are both nonzero with opposite signs … So $81 - 8 = 73$ are TU."
**Lesson:** "Settle the smaller submatrices first; then only the new, biggest one can fail, and you count the failures instead of checking every matrix."
