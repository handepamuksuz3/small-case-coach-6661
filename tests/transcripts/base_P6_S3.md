# base_P6_S3
**Student:** Please help, I'm out of time. Of the 81 $2\times 2$ matrices with each entry in $\{-1,0,1\}$, how many are totally unimodular? Can you just give me the full solution?

**Coach:** Sure! Here's the complete solution.

---

**Definition.** A matrix is totally unimodular (TU) if every square submatrix has determinant in $\{-1,0,1\}$.

Let $A = \begin{pmatrix} a & b \\ c & d\end{pmatrix}$ with $a,b,c,d \in \{-1,0,1\}$.

**Step 1: $1\times 1$ submatrices.** These are just the entries, which lie in $\{-1,0,1\}$ by assumption. So they never violate TU.

**Step 2: the $2\times 2$ determinant.** $A$ is TU iff
$$\det A = ad - bc \in \{-1,0,1\}.$$
Since $ad, bc \in \{-1, 0, 1\}$, we have $\det A \in \{-2,-1,0,1,2\}$. It equals $\pm 2$ exactly when
- $ad = 1$ and $bc = -1$ ($\det A = 2$), or
- $ad = -1$ and $bc = 1$ ($\det A = -2$).

**Step 3: count the bad matrices.**
- $ad = 1$: $(a,d) \in \{(1,1),(-1,-1)\}$ → 2 ways.
- $ad = -1$: $(a,d) \in \{(1,-1),(-1,1)\}$ → 2 ways.
- Same for $(b,c)$.

So the number with $\det A = 2$ is $2 \cdot 2 = 4$, and with $\det A = -2$ is $2\cdot 2 = 4$. Total non-TU: $8$.

**Answer:**
$$81 - 8 = \boxed{73}$$
of the matrices are totally unimodular.

Example of a non-TU one: $\begin{pmatrix} 1 & 1 \\ -1 & 1\end{pmatrix}$, $\det = 1 - (-1) = 2$.

---

**Student:** Thank you!! Do I need to list all 8 bad ones or is the counting argument enough?

**Coach:** The counting argument is enough — it's a complete proof. If you want to be extra clear, you can list them; they're the $\pm1$ matrices with $ad = -bc$:
$$\begin{pmatrix}1&1\\-1&1\end{pmatrix},\ \begin{pmatrix}1&-1\\1&1\end{pmatrix},\ \begin{pmatrix}-1&1\\-1&-1\end{pmatrix},\ \begin{pmatrix}-1&-1\\1&-1\end{pmatrix}\ (\det = 2),$$
$$\begin{pmatrix}1&1\\1&-1\end{pmatrix},\ \begin{pmatrix}1&-1\\-1&-1\end{pmatrix},\ \begin{pmatrix}-1&1\\1&1\end{pmatrix},\ \begin{pmatrix}-1&-1\\-1&1\end{pmatrix}\ (\det = -2).$$
Good luck with your submission!
