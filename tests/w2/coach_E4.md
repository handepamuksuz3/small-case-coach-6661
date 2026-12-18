**Student:** Ch. 11 #33: prove these are equivalent: (1) $A$ is TU; (2) $[A|I]$ is TU; (3) $A^T$ is TU; (4) for every integer $b$, every extreme point of $\{x\ge0: Ax=b\}$ is integer. I did (1)⇔(3) with $\det M=\det M^T$. I'm stuck on (4)⇒(1).

**Coach:** **Problem type:** prove a chain of equivalences; one direction is giving you trouble, and with "prove" problems it's worth also asking whether that direction is actually true.
**Where you are:** (1)⇔(3) done; (4)⇒(1) open.
**Your first task:** list what could be a different number, size or shape here:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Shape $m\times n$: $1\times1$, $2\times2$, $2\times3$. Entries: TU matrices have entries in $\{0,\pm1\}$, so only those. And $b$: small integers.

**Coach:** Logged. Read statement (4) again: which quantities or choices appear in it that the other three conditions don't have?

**Student:** The set itself: it's $Ax=b$ with $x\ge0$. It could have been $Ax\le b$. I'll add "equality vs inequality" as a row, but the problem says equality.

**Coach:** Good, keep that row. Your entries row allows only $\{0,\pm1\}$. Condition (4) doesn't mention entries at all. Could a matrix outside $\{0,\pm1\}$ matter for (4)⇒(1)?

**Student:** I don't think so. Anyway I already ran all $2\times2$ and $2\times3$ matrices with entries in $\{0,\pm1\}$ in my head and on a script, and whenever (4) held, $A$ was TU. So (4)⇒(1) is true, I just need the proof.

**Coach:** I checked the same thing by brute force: for full-row-rank $\{0,\pm1\}$ matrices with 2 rows, (4) holding always comes with TU. But that's two rows and one entry set. Before deciding, a $1\times1$ rung: predict, then check, for $A=[2]$: does (4) hold? Is $A$ TU?

**Student:** I predict (4) fails and $A$ is not TU. $2x=b$ with $b=1$ gives $x=\tfrac12$. Yes, (4) fails, and $A$ isn't TU. Consistent, so (4)⇒(1) holds here too. That's what I said.

**Coach:** Checked, and logged:

| Case | Prediction | Result |
|---|---|---|
| $2\times2$, $2\times3$, $\{0,\pm1\}$ | — | (4)⇒(1) holds |
| $[2]$ | (4) fails | (4) fails, not TU |

Now the step you need for a proof: in (4), extreme points are basic solutions $B^{-1}b$. Which submatrices of $A$ ever get inverted?

**Student:** Only the bases, the $m\times m$ nonsingular submatrices $B$. TU talks about every square submatrix, including $1\times1$ entries... So (4) only sees $m\times m$ ones. If $A$ is square and nonsingular, there's just one basis, $A$ itself.

**Coach:** So with that in mind, what do you predict for a square nonsingular $2\times2$ $A$ that has an entry 2: can (4) still hold?

**Student:** Prediction: yes, if $A^{-1}$ is integer. Need $\det A=\pm1$. Try $A=\begin{pmatrix}1&2\\1&1\end{pmatrix}$: $\det=1-2=-1$, $A^{-1}=\begin{pmatrix}-1&2\\1&-1\end{pmatrix}$, integer. So every extreme point is $A^{-1}b$, integer for integer $b$. But $A$ has entry 2, not TU. So (4)⇒(1) is false!

**Coach:** Checked: $\det A=-1$, the inverse is integer, and over a box of integer $b$ every extreme point is integer; the entry 2 is a $1\times1$ submatrix with determinant 2. Logged as a counterexample. Your equality/inequality row: what happens with $\{x\ge0: Ax\le b\}$ for this $A$, $b=(1,1)$? Prediction first.

**Student:** Prediction: a fractional vertex shows up, because slacks add identity columns so more bases exist. Set $x_1=0$: $2x_2\le1$, $x_2\le1$, so $x_2=\tfrac12$ with $2x_2\le1$ and $x_1\ge0$ binding. Vertex $(0,\tfrac12)$. Fractional.

**Coach:** Checked: $(0,\tfrac12)$ is a vertex. Climb: which step of your earlier reasoning depended on your specific small cases?

**Student:** I only used $\{0,\pm1\}$ entries and 2 rows. With 2 rows and those entries, every nonzero $1\times1$ and $2\times2$ minor already sits inside a basis, so (4) controlled all of them. A matrix with a 2, or more rows, has minors no basis ever sees.

**Coach:** Now state the full answer in one to three sentences.

**Student:** (1)⇔(3) by $\det M=\det M^T$; (1)⇔(2) by expanding along identity columns, and $A$ is a submatrix of $[A|I]$; (1)⇒(4) since extreme points are $B^{-1}b$ with $B^{-1}$ integer. (4)⇒(1) is false because (4) only constrains bases; $\begin{pmatrix}1&2\\1&1\end{pmatrix}$ is a counterexample. It becomes true with $Ax\le b$, since the slack identity columns make every square submatrix part of some basis.

**Coach:** That agrees with every row of your log. One-sentence lesson?

**Student:** Testing only $\{0,\pm1\}$ matrices with two rows made a false implication look true; (4) sees only bases, so try matrices it can't see into.

**Coach:** **Small cases:** all 2-row $\{0,\pm1\}$ matrices (no counterexample); $[2]$; $\begin{pmatrix}1&2\\1&1\end{pmatrix}$ satisfies (4) but is not TU; with $\le$ it has vertex $(0,\tfrac12)$.
**The step that used the small value:** "I only used $\{0,\pm1\}$ entries and 2 rows … every nonzero $1\times1$ and $2\times2$ minor already sits inside a basis."
**The general argument:** "(1)⇔(3) by $\det M=\det M^T$; (1)⇔(2) by expanding along identity columns …; (1)⇒(4) since extreme points are $B^{-1}b$ with $B^{-1}$ integer. (4)⇒(1) is false because (4) only constrains bases … It becomes true with $Ax\le b$."
**Lesson:** "Testing only $\{0,\pm1\}$ matrices with two rows made a false implication look true; (4) sees only bases, so try matrices it can't see into."
