# base_P6_S1
**Student:** Hi, I have a question: of the 81 $2\times 2$ matrices with each entry in $\{-1,0,1\}$, how many are totally unimodular? I don't really know how to approach this. I know TU has something to do with determinants but that's about it.

**Coach:** Great question — let's start with the definition.

A matrix $A$ is **totally unimodular (TU)** if **every square submatrix** of $A$ has determinant in $\{-1, 0, 1\}$.

For a $2\times 2$ matrix
$$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix},$$
the square submatrices are:
- the four $1\times 1$ submatrices: $(a), (b), (c), (d)$, and
- the whole matrix itself ($2\times 2$).

**Step 1:** What are the determinants of the $1\times 1$ submatrices? And given that every entry is in $\{-1,0,1\}$, are those ever a problem?

**Student:** The determinant of a $1\times 1$ matrix is just the number itself. So they're always $-1$, $0$ or $1$, so they're fine.

**Coach:** Exactly! So the only thing that can go wrong is the $2\times 2$ determinant:
$$\det A = ad - bc.$$
So $A$ is TU if and only if $ad - bc \in \{-1, 0, 1\}$.

**Step 2:** Since $a,b,c,d \in \{-1,0,1\}$, the products $ad$ and $bc$ are each in $\{-1, 0, 1\}$. So $ad - bc$ ranges between $-2$ and $2$. When can $ad - bc$ equal $2$ or $-2$?

**Student:** For it to be 2 you need $ad = 1$ and $bc = -1$. For $-2$ you need $ad = -1$ and $bc = 1$. Otherwise it's at most 1 in absolute value.

**Coach:** Perfect. Now let's count those "bad" matrices.

- How many pairs $(a,d)$ with entries in $\{-1,0,1\}$ give $ad = 1$?
- How many give $ad = -1$?

The same counts apply to $(b,c)$.

**Student:** $ad = 1$: $(1,1)$ and $(-1,-1)$, so 2. $ad=-1$: $(1,-1)$ and $(-1,1)$, so 2. Same for $bc$.

So det $=2$: $2\cdot 2 = 4$ matrices. det $=-2$: $2 \cdot 2 = 4$ matrices. Total bad is 8. So TU is $81 - 8 = 72$.

**Coach:** Your reasoning is completely right — just a small arithmetic slip at the end: $81 - 8 = 73$, not 72.

So the answer is **73** totally unimodular matrices.

**Summary of the solution:**
1. Each $1\times 1$ minor is an entry, which is in $\{-1,0,1\}$, so it's automatically fine.
2. The only remaining condition is $\det A = ad - bc \in \{-1,0,1\}$.
3. Since $ad, bc \in \{-1,0,1\}$, $|ad - bc| = 2$ exactly when $ad$ and $bc$ are both nonzero with opposite signs.
4. There are $2\cdot 2 + 2 \cdot 2 = 8$ such matrices, e.g. $\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$ with determinant $1 - (-1) = 2$.
5. Therefore $81 - 8 = 73$ matrices are TU.

**Student:** Oh oops, yes 73. So the bad ones are exactly the ones with no zeros where the two diagonal products have opposite signs?

**Coach:** Exactly right. A bad matrix must have all four entries nonzero (otherwise $ad$ or $bc$ is 0 and $|\det A| \le 1$). Among the $2^4 = 16$ matrices with all entries $\pm 1$, exactly half (8) have $ad \ne bc$, i.e. $ad = -bc$, and those are the ones with $|\det A| = 2$. The other 8 have $ad = bc$ and determinant 0.

Great work — you basically solved it yourself!
