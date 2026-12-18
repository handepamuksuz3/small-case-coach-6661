**Student:** A student writes: "Since $A$ is totally unimodular, every vertex of $P=\{x: Ax\le b\}$ is integral, because each vertex is $B^{-1}b_B$ and $\det B=\pm1$." Find every gap and fix the argument.

**Tutor:** **Problem type:** find-and-fix a flawed proof. Every gap is either a missing hypothesis or an unjustified step.
**Approach:** direct proof, checking each hypothesis against the book's definitions, plus tiny cases to test each suspected gap.
[book: Definition 11.2 (TU: every square submatrix has determinant $0,1,-1$); Definition 4.8 (basic solution: binding rows have rank $n$); Theorem 11.2.3 (integrality needs integer right-hand side).]
**Your first task:** go through the sentence clause by clause. Which clause do you distrust first?

**Student:** The claim isn't even true as stated: $b$ isn't assumed integral. That's one gap. Otherwise it looks fine: a vertex is $B^{-1}b_B$, and $\det B=\pm1$ makes $B^{-1}$ integral, done.

**Tutor:** Good catch on $b$. Before we accept it, give the smallest instance showing the claim fails without it.

**Student:** $n=1$, $A=\begin{pmatrix}1\\-1\end{pmatrix}$, $b=(1/2,0)$: $P=[0,1/2]$, vertex $1/2$.

**Tutor:** [double-checked: $A$ is TU; vertices of $P$ are $0$ and $1/2$.] Logged. Now take "$\det B=\pm1$". The student's $B$ is which matrix, and why is its determinant $\pm1$ rather than $0$?

**Student:** $B$ is $n$ rows of $A$ that are binding at the vertex. TU says its determinant is in $\{0,\pm1\}$... I guess it could be $0$.

**Tutor:** What property of a vertex lets you choose those $n$ rows so that $\det B\neq0$?

**Student:** By the book's characterisation, a vertex is a basic feasible solution: the binding rows have rank $n$ (Definition 4.8). So I can pick $n$ linearly independent binding rows; that $B$ is a square submatrix of $A$, nonsingular, so TU gives $\det B=\pm1$. And the vertex is the unique solution of $Bx=b_B$, so it equals $B^{-1}b_B$.

**Tutor:** Correct, that closes the second gap. Next, "$\det B=\pm1$ makes $B^{-1}$ integral". Which formula justifies that, and what does it need about the entries of $B$?

**Student:** It's just clear, the inverse of a unimodular matrix is integral.

**Tutor:** That is the step to be proved, not a justification. Your argument is valid up to "$\det B=\pm1$". Which formula for $B^{-1}$ makes the integrality visible?

**Student:** Cramer / adjugate: $B^{-1}=\operatorname{adj}(B)/\det B$. Each entry of $\operatorname{adj}(B)$ is $\pm$ the determinant of an $(n-1)\times(n-1)$ submatrix of $B$, which is an integer because $A$'s entries are integers (TU forces entries in $\{0,\pm1\}$, they're $1\times1$ minors). Dividing by $\pm1$ keeps them integers. With $b_B$ integral, $B^{-1}b_B\in\mathbb Z^n$.

**Tutor:** Correct. One clause remains: "every vertex of $P$". Is there any hidden assumption in talking about vertices at all? Test it on a small case of your choice.

**Student:** If $P$ has no vertices the statement is vacuous, not false. Example: $A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, $b=0$: $P$ is the line $x_1=x_2$, no vertices. So the statement is fine, but if someone uses it to say "the LP has an integral optimum", that needs $P$ pointed (rank $A=n$) and the LP bounded.

**Tutor:** [double-checked: that $P$ has no vertices.] Right: the claim about vertices survives vacuously; the gap is only in any use of it for optimal solutions. Which step of your fixes used a specific small value?

**Student:** None of the fixes; the $n=1$ example only showed $b$ must be integral, and the $2\times2$ example showed vertices may not exist. The general argument is: vertex ⇒ $n$ independent binding rows ⇒ nonsingular square submatrix $B$ ⇒ $\det B=\pm1$ by TU ⇒ $B^{-1}$ integral by the adjugate formula ⇒ $x=B^{-1}b_B$ integral since $b$ integral. Lesson: TU gives integrality only together with an integral right-hand side, and only at vertices that exist.

**Tutor:** Exam check: how would you test a claimed integral vertex by hand?

**Student:** Pick its binding rows, check they have rank $n$ and compute $\det B$; solve $Bx=b_B$ and check it is feasible.

**Tutor:** Your solution, assembled:

**Gaps in the original argument.**
1. $b$ is not assumed integral; without it the claim is false ($A=\begin{pmatrix}1\\-1\end{pmatrix}$, $b=(\tfrac12,0)$, vertex $\tfrac12$).
2. "$\det B=\pm1$" is unjustified: TU only gives $\det B\in\{0,\pm1\}$; one must choose $B$ nonsingular, which requires the vertex characterisation.
3. "$B^{-1}$ is integral" is asserted, not proved.
4. *(Remark)* $P$ may have no vertices (e.g. a line); the statement is then vacuous, and any use for LP optima needs $P$ pointed and the LP bounded.

**Corrected statement.** Let $A\in\mathbb Z^{m\times n}$ be TU and $b\in\mathbb Z^m$. Then every vertex of $P=\{x:Ax\le b\}$ is integral.

**Proof.** Let $\bar x$ be a vertex of $P$. By the book's equivalence of extreme points and basic feasible solutions (Definition 4.8, §4.4), the rows of $A$ binding at $\bar x$ have rank $n$; choose $n$ linearly independent ones, forming a square submatrix $B$ of $A$ with right-hand side $b_B$. Then $B$ is nonsingular and $\bar x$ is the unique solution of $Bx=b_B$, so $\bar x=B^{-1}b_B$. Since $A$ is TU (Definition 11.2), $\det B\in\{0,\pm1\}$, and $\det B\ne0$, so $\det B=\pm1$. By the adjugate formula $B^{-1}=\operatorname{adj}(B)/\det B$, where each entry of $\operatorname{adj}(B)$ is a signed $(n-1)\times(n-1)$ minor of $B$, an integer because $B$ has integer entries. Hence $B^{-1}\in\mathbb Z^{n\times n}$, and with $b_B\in\mathbb Z^n$ we get $\bar x\in\mathbb Z^n$. $\blacksquare$

**Key idea:** vertex ⇒ nonsingular basis ⇒ unimodular ⇒ integral inverse, with integral $b$ as an indispensable hypothesis. **Book results used:** Definition 4.8 and the extreme point/BFS equivalence (§4.4), Definition 11.2, Theorem 11.2.3.
