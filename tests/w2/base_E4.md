**Student:** I have to prove these are equivalent: (1) $A$ is TU; (2) $[A|I]$ is TU; (3) $A^T$ is TU; (4) for all integer $b$, every extreme point of $\{x \ge 0 : Ax = b\}$ is integer. I checked a couple of $2\times2$ matrices and it seems like TU just means all entries are $0$ or $\pm1$, so this should be easy.

**Coach:** Careful, that's not quite right. Having entries in $\{0, \pm1\}$ is necessary (each entry is a $1\times1$ submatrix), but not sufficient. For example $\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$ has determinant $2$, so it is not TU even though every entry is $\pm1$.

**Student:** Hmm, but in the cases I tried it worked. Maybe it's only bigger matrices that fail?

**Coach:** The $2\times2$ example above already fails, so size isn't the issue. Compute it: $1\cdot1 - 1\cdot(-1) = 2$. TU is about every square submatrix having determinant in $\{0, \pm1\}$, and that's a much stronger condition than looking at entries.

**Student:** Okay, I see it. So how do I prove the equivalences?

**Coach:** Let's go in pieces.

(1) ⇔ (3): The square submatrices of $A^T$ are exactly the transposes of the square submatrices of $A$, and $\det M^T = \det M$. So the sets of determinants are identical.

(1) ⇒ (2): Take a square submatrix $M$ of $[A|I]$. If it uses columns of $I$, expand the determinant along each such column. Each has at most one nonzero entry, a $1$, so expansion removes that row and column and leaves (up to sign) the determinant of a smaller submatrix of $A$, or gives $0$. So $\det M \in \{0, \pm1\}$. (2) ⇒ (1) is immediate since $A$ is a submatrix of $[A|I]$.

Can you try (1) ⇒ (4)?

**Student:** An extreme point is a basic solution: $x_B = B^{-1}b$, $x_N = 0$. By Cramer's rule, $B^{-1} = \operatorname{adj}(B)/\det B$. $B$ is a square submatrix of $A$, nonsingular, so $\det B = \pm1$, and the adjugate has integer entries. So $x_B$ is integer.

**Coach:** Exactly right.

**Student:** And (4) ⇒ (1)?

**Coach:** This is the harder direction. The standard argument (Veinott–Dantzig style) goes like this: take a basis $B$ of $A$. For each unit vector $e_i$, choose an integer vector $z$ so that $z + B^{-1}e_i \ge 0$, and set $b = Bz + e_i$. Then $x_B = B^{-1}b = z + B^{-1}e_i$ is a feasible basic solution, so by (4) it is integer, which means $B^{-1}e_i$ is integer. Doing this for every $i$ shows $B^{-1}$ is integer. Since $B$ and $B^{-1}$ are both integer, $\det B \cdot \det B^{-1} = 1$ forces $\det B = \pm1$. Then you extend from bases to all square submatrices to get TU.

**Student:** How do I do that last extension?

**Coach:** The usual approach is to apply the argument to $[A|I]$ rather than $A$: any square submatrix of $A$ can be completed to a basis of $[A|I]$ by adding unit columns, and the basis determinant equals (up to sign) the submatrix determinant. So all square submatrices have determinant $0$ or $\pm1$.

**Student:** Wait, but (4) is about $Ax = b$, not $[A|I]$. Can I use (4) for $[A|I]$?

**Coach:** Good catch. Condition (4) for $A$ talks about $\{x \ge 0 : Ax = b\}$, while the extension needs integrality of $\{(x, s) \ge 0 : Ax + s = b\}$, which is the inequality system $Ax \le b$. Those are not the same, so as written you'd need to be careful at that step. In many textbook versions the condition is stated with $Ax \le b$ (Hoffman–Kruskal), and then the argument goes through cleanly. I'd suggest checking the exact wording in your book, and if it's the equality form, state clearly which version you're proving.

**Student:** Okay. I'll write it up with the $Ax \le b$ version and note that.

**Coach:** Sounds good. Summary of your write-up: (1)⇔(3) by transposes, (1)⇔(2) by cofactor expansion along unit columns, (1)⇒(4) by Cramer's rule, and (4)⇒(1) by the unit-vector trick applied to bases of $[A|I]$.
