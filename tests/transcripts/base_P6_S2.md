# base_P6_S2
**Student:** Problem: of the 81 $2\times2$ matrices with entries in $\{-1,0,1\}$, how many are totally unimodular? I tried a few. The identity is TU, the zero matrix is TU. $\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ has det $-2$ so not TU, and $\begin{pmatrix}1&-1\\1&1\end{pmatrix}$ has det $2$, not TU. So the pattern is: if all four entries are nonzero, the determinant is $\pm 2$, so it's not TU. Any matrix with a zero is fine. There are $2^4 = 16$ matrices with no zeros, so the answer is $81 - 16 = 65$. Right?

**Coach:** You've got a good setup, and part of your reasoning is correct:

- Since entries are in $\{-1,0,1\}$, all $1\times 1$ minors are fine, so a $2\times 2$ matrix here is TU iff $\det = ad - bc \in \{-1,0,1\}$.
- If any entry is $0$, then $ad = 0$ or $bc = 0$, so $|ad - bc| \le 1$ and the matrix is TU. ✓

But the claim "if all entries are nonzero then $\det = \pm 2$" isn't true. Consider the all-ones matrix:
$$\begin{pmatrix} 1 & 1 \\ 1 & 1\end{pmatrix}, \quad \det = 1\cdot 1 - 1 \cdot 1 = 0.$$
That has no zeros, but it's TU. So $65$ undercounts.

**Student:** Ok, but that's kind of a special case, the all ones matrix. I think the pattern is clear that the nonzero ones are basically the bad ones, maybe I just subtract 1 or 2 for special cases like that?

**Coach:** It's not just one or two special cases — it's exactly half of the 16. Let's look carefully.

For a matrix with all entries $\pm 1$, both products $ad$ and $bc$ are $\pm 1$. Then:
- If $ad = bc$, then $\det = ad - bc = 0$ → TU.
- If $ad = -bc$, then $\det = \pm 2$ → not TU.

Counting: $ad = 1$ for 2 choices of $(a,d)$, namely $(1,1),(-1,-1)$; and $ad = -1$ for 2 choices, $(1,-1),(-1,1)$. Same for $(b,c)$.
- $ad = bc$: $2\cdot 2 + 2\cdot 2 = 8$ matrices (det $0$).
- $ad = -bc$: $2\cdot 2 + 2\cdot 2 = 8$ matrices (det $\pm 2$).

Examples of the TU ones: $\begin{pmatrix}1&1\\1&1\end{pmatrix}$, $\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, $\begin{pmatrix}-1&1\\-1&1\end{pmatrix}$, … all have determinant 0.

So the number of non-TU matrices is 8, and the answer is
$$81 - 8 = 73.$$

**Student:** Ah ok. So the rule is: no zeros AND the diagonal products disagree. So 73.

**Coach:** Exactly! To summarize:
1. TU here $\iff$ $|ad - bc| \le 1$ (the $1\times1$ minors are automatically fine).
2. $|ad - bc| = 2$ only if $ad$ and $bc$ are both nonzero with opposite signs.
3. That happens for $4 + 4 = 8$ matrices.
4. So $81 - 8 = \boxed{73}$ matrices are totally unimodular.

A good general lesson from this one: checking a few examples is great for intuition, but before turning a pattern into a count, it's worth testing it against a case that looks different (like all entries equal).

**Student:** Got it, thanks.

**Coach:** You're welcome!
