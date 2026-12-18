**Student:** Ch. 3 #10: prove a matrix can't have more than one saddlepoint (an entry that is minimal in its row and maximal in its column). I checked a couple of $2\times2$ matrices and each had at most one, so I think it's just true. How do I write the proof?

**Coach:** **Problem type:** a "prove" problem, though a quick check that the claim really holds is part of the job. **Where you are:** you tested two $2\times2$ matrices and found at most one saddlepoint each. We are in Stage 1, SHRINK. **Your first task:** list everything in this problem that could be a different number, size or shape, one per row:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** | Parameter | Meaning | Smallest | Try |
|---|---|---|---|
| rows $m$ | number of rows | 1 | 2 |
| columns $n$ | number of columns | 1 | 2 |
| entries | the numbers in the matrix | any | random integers |

**Coach:** Good start. Read the statement again: which words describe *how* an entry compares with the others? Could those comparisons be changed without changing the question?

**Student:** "Minimal" and "maximal". I guess minimal could mean strictly smaller than everything else in the row, or just less than or equal. The book doesn't say strictly, so less than or equal.

**Coach:** Logged as a row: strict vs. non-strict. Now look at your "entries" row: you wrote "random integers". Do your test matrices ever have equal entries?

**Student:** No, my two examples were $\begin{pmatrix}1&3\\2&4\end{pmatrix}$ and $\begin{pmatrix}5&2\\1&7\end{pmatrix}$, all different. But I don't think ties change anything, the argument should be the same. Honestly $2\times2$ is enough to see the pattern.

**Coach:** Maybe, but your ladder starts at $2\times2$ and never uses ties, and that is exactly where a pattern could be hiding. Before you write a proof, make a prediction: if some entries are allowed to be equal, will there still be at most one saddlepoint? Add a row "ties allowed: yes / no", and let your size values start from the smallest matrix that has more than one entry.

**Student:** Fine. Table now: $m\times n$ = $1\times1$, $1\times2$, $2\times2$; ties: no, then yes; strict vs non-strict. Prediction: still at most one, ties shouldn't matter.

**Coach:** Prediction logged. Stage 2, SOLVE. Start at the bottom: a $1\times1$ matrix, then a $1\times2$ matrix where you are allowed to repeat a value. How many saddlepoints does each have, with the non-strict definition?

**Student:** $1\times1$: just one entry, it's trivially min of its row and max of its column, so one. $1\times2$ with a tie... take $[0\ \ 0]$. The row min is 0, both entries are $\le$ everything in the row. Each column has one entry so each is max of its column. So both are saddlepoints. Two! Huh, that breaks my prediction.

**Coach:** Checked: $[0\ \ 0]$ has two saddlepoints under the non-strict definition, so the claim as written is false.

| Case | Result | Notes |
|---|---|---|
| $1\times1$ | 1 saddlepoint | trivial |
| $1\times2$, $[0\ 0]$ | 2 saddlepoints | prediction "at most one" failed; tie |
| $2\times2$ distinct (your two) | at most 1 | no ties |

Stage 3, SPOT. In your $[0\ 0]$ example, compare the *values* of the two saddlepoints. What do you expect in a $2\times2$ with ties that has two saddlepoints: same values or different?

**Student:** In $[0\ 0]$ they're both 0. I'd guess they always have the same value. Let me try $\begin{pmatrix}1&1\\0&0\end{pmatrix}$. Row 1 min is 1, both entries; column maxima are 1 and 1. So $(1,1)$ and $(1,2)$ are saddlepoints, both value 1. Row 2: min 0, but column max is 1, so no. Same value again.

**Coach:** Checked: $(1,1)$ and $(1,2)$ are the only saddlepoints, both equal to 1. Your guess held on the next rung. Now try to see *why*: suppose $(i,j)$ and $(k,l)$ are both saddlepoints. Which other entries of the matrix are connected to both of them by a shared row or column?

**Student:** $A_{il}$ is in row $i$ with $A_{ij}$ and in column $l$ with $A_{kl}$. And $A_{kj}$ is in row $k$ with $A_{kl}$ and column $j$ with $A_{ij}$. So $A_{ij}\le A_{il}$ (row min), $A_{il}\le A_{kl}$ (column max), $A_{kl}\le A_{kj}$ (row min), $A_{kj}\le A_{ij}$ (column max). That's a loop, so all are equal: $A_{ij}=A_{kl}$.

**Coach:** That chain is right. Stage 4, CLIMB. Which step of your small-case reasoning used the specific example, the fact that the entries were tied?

**Student:** In $[0\ 0]$ the tie is what let both entries be "minimal" in the row. With distinct entries a row has only one minimum. And in the chain, the $\le$ signs can all be equalities only because ties are allowed.

**Coach:** So what is the general answer for an $m\times n$ matrix, both for the statement as written and for a version that is true? One to three sentences.

**Student:** As written it's false: $[0\ 0]$ has two saddlepoints. What is true is that all saddlepoints have the same value, by the chain $A_{ij}\le A_{il}\le A_{kl}\le A_{kj}\le A_{ij}$. If minimal/maximal are strict, the chain would be strict, giving $A_{ij}<A_{ij}$, so then there's at most one.

**Coach:** Does that agree with every case in your log, including the $1\times1$ and your distinct-entry $2\times2$ ones? If yes, write your one-sentence lesson.

**Student:** Yes, distinct entries are a strict case, so at most one, which matches. Lesson: test with ties, because distinct "random" entries hid the counterexample.

**Coach:** **Small cases:** $1\times1$ (one), $[0\ 0]$ (two, both 0), $\begin{pmatrix}1&1\\0&0\end{pmatrix}$ (two, both 1), distinct $2\times2$ (at most one).
**The step that used the small value:** "the tie is what let both entries be 'minimal' in the row… the $\le$ signs can all be equalities only because ties are allowed."
**The general argument:** "As written it's false: $[0\ 0]$ has two saddlepoints. What is true is that all saddlepoints have the same value, by the chain $A_{ij}\le A_{il}\le A_{kl}\le A_{kj}\le A_{ij}$. If minimal/maximal are strict, the chain would be strict, giving $A_{ij}<A_{ij}$, so then there's at most one."
**Lesson:** "Test with ties, because distinct 'random' entries hid the counterexample."
