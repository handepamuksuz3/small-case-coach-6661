**Student:** Consider the minimum-cost flow LP $\min\mathbf{c}\cdot\mathbf{x}$ s.t. $A^G\mathbf{x}=\mathbf{b}$, $\mathbf{l}\le\mathbf{x}\le\mathbf{u}$, where $A^G$ is the arc-node incidence matrix of a directed graph and $\mathbf{b},\mathbf{l},\mathbf{u}$ are integer. Prove that if the LP has an optimal solution then it has an integer optimal solution. My proof: $A^G$ is TU, so every optimal solution is integer. Done?

**Tutor:** **Problem type:** prove an existence statement ("has an integer optimal solution"); a direct proof from book theorems fits, with one small case to test your claim.
**Where you are:** you have an idea; let's test its key sentence.
[book_lookup: incidence matrix] -> Definition 11.3, Theorem 11.2.2, Theorem 11.2.3
First, look at the precise statement of Theorem 11.2.3 (§11.2). Which solutions does it say are integer: every feasible solution, every optimal one, or some smaller class?

**Student:** "Every basic solution to the primal system $A^G\mathbf{x}=\mathbf{b},\mathbf{l}\le\mathbf{x}\le\mathbf{u}$ is integer", for $\mathbf{b},\mathbf{l},\mathbf{u}$ integer. So basic solutions. But optimal solutions are basic, right?

**Tutor:** Test that on the smallest graph where it could fail. What is the smallest directed graph in which a unit of flow could go from one node to another in two different ways at the same cost? Write its LP.

**Student:** Two nodes $s,t$, two parallel arcs $s\to t$. $\mathbf{b}=(1,-1)$, $\mathbf{l}=\mathbf{0}$, $\mathbf{u}=(1,1)$, $\mathbf{c}=(1,1)$. Constraint $x_1+x_2=1$ (the $t$ row is the same up to sign), $0\le x_i\le 1$. Every feasible point costs $1$... so $x=(\tfrac12,\tfrac12)$ is optimal and not integer.

**Tutor:** [double-checked: checkOptimal on $\max(-x_1-x_2)$ with $x_1+x_2=1$, $0\le\mathbf{x}\le\mathbf{1}$, $\mathbf{x}=(\tfrac12,\tfrac12)$, dual certificate $\mathbf{y}=(0,1,0,0,0,0)$ -> ok; isTU of the incidence rows -> TU] Confirmed: in your own example $A^G$ is TU and $\mathbf{b},\mathbf{l},\mathbf{u}$ are integer, yet $(\tfrac12,\tfrac12)$ is optimal. So "every optimal solution is integer" is false. What does the problem actually ask you to show, "every" or "some"?

**Student:** "Has an integer optimal solution", so just some. OK: so I need an optimal solution that is basic, and then Theorem 11.2.3 makes it integer. In my example $(1,0)$ works.

**Tutor:** Right plan. Now the step "there is an optimal basic solution": why is it true here? Which book theorem gives an optimal basic solution, and what are its hypotheses?

**Student:** The fundamental theorem, I think: if the LP has an optimum then it has a basic optimum.

**Tutor:** [book_lookup: optimal extreme point pointed] -> Theorem 4.4.8, Definition 4.10
[book_lookup: Theorem 4.4.5] -> Theorem 4.4.5
Close, but check the exact statement of Theorem 4.4.8. It is not stated for every polyhedron. Which hypothesis on the feasible set does it need?

**Student:** "$P$ pointed nonempty." Hmm, so I need to show our feasible set is pointed. Pointed means it has an extreme point (Def 4.10). I'd use Theorem 4.4.5: nonempty and contains no line.

**Tutor:** Good. Check those two hypotheses for $P=\{\mathbf{x}:A^G\mathbf{x}=\mathbf{b},\ \mathbf{l}\le\mathbf{x}\le\mathbf{u}\}$, one at a time. Why is it nonempty, and why does it contain no line?

**Student:** Nonempty: the LP has an optimal solution, which is feasible. No line: a line is $\{\mathbf{x}+\lambda\mathbf{d}:\lambda\in\Re\}$ with $\mathbf{d}\ne\mathbf{0}$. Some $d_j\ne0$, so $x_j+\lambda d_j$ is unbounded in $\lambda$, which breaks $l_j\le x_j\le u_j$. So no line. Also $P$ is a polyhedron: write $A^G\mathbf{x}=\mathbf{b}$ as $A^G\mathbf{x}\le\mathbf{b}$, $-A^G\mathbf{x}\le-\mathbf{b}$.

**Tutor:** All correct. Now apply Theorem 4.4.8: which of its two cases can occur, and what does it give you?

**Student:** "Unbounded optimum" can't happen because the LP has an optimal solution (so the min is finite). So there's an optimal solution $\mathbf{x}^*$ that is basic. Then Theorem 11.2.3: $\mathbf{b},\mathbf{l},\mathbf{u}$ integer, so $\mathbf{x}^*$ is integer. Done.

**Tutor:** One hypothesis check on the last step. "Basic" in Theorem 4.4.8 is about $P$ written as inequalities; Theorem 11.2.3 is about the system $A^G\mathbf{x}=\mathbf{b},\ \mathbf{l}\le\mathbf{x}\le\mathbf{u}$. [book_lookup: basic feasible solution] -> Definition 4.8. Is "basic" the same notion in both?

**Student:** Definition 4.8 defines a basic solution of a mixed system $\{\bar A\mathbf{x}=\bar{\mathbf{b}};A\mathbf{x}\le\mathbf{b}\}$: the binding rows have rank $n$. Writing the equality as two opposite inequalities gives the same binding rows (both are always binding, and they span the same space as the rows of $A^G$). So the binding rows have rank $n$ in one form iff in the other. Same notion.

**Tutor:** Established. Two checking questions. In your two-arc example, which feature made "every optimum is integer" fail, and where does the general argument avoid it? And how would you check the result by hand on an exam?

**Student:** The cost tie: both arcs cost $1$, so the whole segment between $(1,0)$ and $(0,1)$ is optimal and its midpoint is fractional. The general argument never claims every optimum is integer; it picks an optimal *basic* one, via pointedness (the box $\mathbf{l}\le\mathbf{x}\le\mathbf{u}$ kills lines) and Thm 4.4.8. Hand check: in the example, the basic optimal solutions are $(1,0)$ and $(0,1)$, both integer, cost $1$.

**Tutor:** Lesson in one sentence?

**Student:** TU plus integer data makes basic solutions integer, not all optimal ones; to get an integer optimum you first need an optimal basic solution, which needs a pointed feasible set.

**Tutor:** **Your solution, assembled:**

*Claim.* Let $P=\{\mathbf{x}:A^G\mathbf{x}=\mathbf{b},\ \mathbf{l}\le\mathbf{x}\le\mathbf{u}\}$ with $A^G$ the arc-node incidence matrix of $G=(V,E)$ (Definition 11.3) and $\mathbf{b},\mathbf{l},\mathbf{u}$ integer. If $\min\{\mathbf{c}\cdot\mathbf{x}:\mathbf{x}\in P\}$ has an optimal solution, it has an integer optimal solution.

*Proof.*
1. $P$ is a polyhedron: $P=\{\mathbf{x}: A^G\mathbf{x}\le\mathbf{b},\ -A^G\mathbf{x}\le-\mathbf{b},\ \mathbf{x}\le\mathbf{u},\ -\mathbf{x}\le-\mathbf{l}\}$.
2. $P\ne\emptyset$, since the LP has an optimal solution, which is feasible.
3. $P$ contains no line: if $\{\mathbf{x}+\lambda\mathbf{d}:\lambda\in\Re\}\subseteq P$ with $\mathbf{d}\ne\mathbf{0}$, pick $j$ with $d_j\ne0$; then $x_j+\lambda d_j$ is unbounded in $\lambda$, contradicting $l_j\le x_j+\lambda d_j\le u_j$.
4. By Theorem 4.4.5, $P$ has an extreme point, so $P$ is pointed (Definition 4.10).
5. By Theorem 4.4.8 applied to $P$ and $\mathbf{c}$, the LP either has unbounded optimum or has an optimal solution that is basic. The first case is excluded because an optimal solution exists. Hence there is an optimal basic solution $\mathbf{x}^*$.
6. By Definition 4.8, $\mathbf{x}^*$ is basic for the system $A^G\mathbf{x}=\mathbf{b},\ \mathbf{l}\le\mathbf{x}\le\mathbf{u}$ as well: the rows $\pm A^G$ in step 1 are always binding and span the same space as the rows of $A^G$, so the binding rows have rank $|E|$ in either form.
7. By Theorem 11.2.3 ($\mathbf{b},\mathbf{l},\mathbf{u}$ integer), every basic solution of that system is integer; so $\mathbf{x}^*$ is an integer optimal solution. $\blacksquare$

*Remark (only "some", not "every").* Two nodes, two parallel arcs, $\mathbf{b}=(1,-1)$, $\mathbf{l}=\mathbf{0}$, $\mathbf{u}=\mathbf{1}$, $\mathbf{c}=(1,1)$: $(\tfrac12,\tfrac12)$ is optimal but not integer; the optimal basic solutions $(1,0)$, $(0,1)$ are integer.

**Key idea:** the bounds make the feasible set pointed, so an optimal basic solution exists, and TU with integer data makes basic solutions integer; uses Definition 11.3, Theorems 4.4.5, 4.4.8, 11.2.3, Definitions 4.8, 4.10.
