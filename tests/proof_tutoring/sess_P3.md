**Student:** I need to prove Theorem 7.1.1 for tightening a binding constraint of (2.1) by $\epsilon>0$. The book says it: $\left|z^{\oplus}(\epsilon)-z^*\right|\ge\alpha\epsilon$. So I want to show the relaxed problem's value $z^{\oplus}(\epsilon)$ moves by at least $\alpha\epsilon$. My idea: relaxing enlarges the feasible region, so $z^{\oplus}(\epsilon)\le z^*$, and then I bound how far it drops.

**Tutor:** [book_lookup: theorem 7.1.1 shadow price] -> Theorem 7.1.1 (p. 297, verified, with an intended reading)

**Problem type:** prove one half of a book theorem (a direct duality proof fits; small cases only as a sanity check).

Before anything else, read the theorem's definitions of $z^{\oplus}(\epsilon)$ and $z^{\ominus}(\epsilon)$ again. Which one is the value when the constraint is *tightened*?

**Student:** $z^{\ominus}(\epsilon)$ is tightened, $z^{\oplus}(\epsilon)$ is relaxed. But the second inequality in the book is printed with $z^{\oplus}$, so I copied it.

**Tutor:** Right to notice. The book prints $z^{\oplus}$ in the second inequality, but that is a misprint: the sentence is about the tightened LP, and the book's own proof treats the tightened case. The intended statement is
$$\left|z^{\ominus}(\epsilon)-z^*\right|\ge\alpha\epsilon.$$
(Indeed the first inequality already says $\left|z^{\oplus}(\epsilon)-z^*\right|\le\alpha\epsilon$; both cannot be the claim unless equality.) So which LP must your argument be about?

**Student:** The tightened one. Okay. But my relaxed-problem argument still works, I think: if relaxing can lower the value by at most $\alpha\epsilon$, then tightening should raise it by at least $\alpha\epsilon$, by symmetry.

**Tutor:** Test that "symmetry" on a concrete case. Take (2.1) with $\min x_1+2x_2$ s.t. $x_1+x_2\ge 2$, $-x_1\ge -3$, $\mathbf{x}\ge\mathbf{0}$. Constraint 1 is binding at the optimum. Compute $z^*$, and the value after tightening constraint 1 by $\epsilon=1$ and by $\epsilon=2$. What does a bound on the *relaxed* change tell you about these?

**Student:** $z^*=2$ at $(2,0)$. Tightened by 1: $x_1+x_2\ge3$, best is $(3,0)$, value $3$. Tightened by 2: $x_1+x_2\ge 4$, but $x_1\le3$, so $(3,1)$, value $5$. The relaxed bound says nothing about these: it is about a different LP.

**Tutor:** [double-checked: tightened by 0, 1, 2 gives optimal values 2, 3, 5 at (2,0), (3,0), (3,1)]
Correct. The changes are $1$ and $3$, so tightening is not a mirror of relaxing: one bound does not imply the other. Your proof needs the tightened LP itself. In terms of (2.1), write the tightened primal and its dual. What changes in the dual, and what does not?

**Student:** Tightened primal: $\min\mathbf{c}\cdot\mathbf{x}$ s.t. $A\mathbf{x}\ge\mathbf{b}+\epsilon\mathbf{e}_i$, $\mathbf{x}\ge\mathbf{0}$. Dual: $\max(\mathbf{b}+\epsilon\mathbf{e}_i)\cdot\boldsymbol{\pi}$ s.t. $\boldsymbol{\pi}^TA\le\mathbf{c}$, $\boldsymbol{\pi}\ge\mathbf{0}$. Only the dual objective changes; the dual feasible region is the same.

**Tutor:** Good. Let $\boldsymbol{\pi}^*$ be an optimal dual solution of the original pair. What can you say about $\boldsymbol{\pi}^*$ in the tightened dual, and which book theorem then gives a lower bound on $z^{\ominus}(\epsilon)$? Look up its exact hypotheses.

**Student:** $\boldsymbol{\pi}^*$ is still dual feasible. Weak duality: any primal-feasible $\mathbf{x}$ of the tightened LP has $\mathbf{c}\cdot\mathbf{x}\ge(\mathbf{b}+\epsilon\mathbf{e}_i)\cdot\boldsymbol{\pi}^*$. So $z^{\ominus}(\epsilon)\ge\mathbf{b}\cdot\boldsymbol{\pi}^*+\epsilon\pi_i^*$.

**Tutor:** [book_lookup: weak duality theorem] -> Theorem 2.1.1 (Weak Duality), p. 82

Theorem 2.1.1 needs $\tilde{\mathbf{x}}$ feasible for (2.1) and $\tilde{\boldsymbol{\pi}}$ feasible for (2.2). Here the "(2.1)" is the tightened LP with right-hand side $\mathbf{b}+\epsilon\mathbf{e}_i$; you checked the dual side. Which hypothesis could fail, and what happens to $z^{\ominus}(\epsilon)$ then?

**Student:** The tightened primal might be infeasible. Then there is no $\mathbf{x}$, and by convention the min is $+\infty$, so $z^{\ominus}(\epsilon)\ge$ anything holds trivially. Otherwise weak duality applies to every feasible $\mathbf{x}$, so it holds for the infimum too.

**Tutor:** Good, both cases covered. Now connect $\mathbf{b}\cdot\boldsymbol{\pi}^*$ to $z^*$. Which result, and are its hypotheses met?

**Student:** Strong duality: $z^*=\mathbf{b}\cdot\boldsymbol{\pi}^*$.

**Tutor:** [book_lookup: strong duality theorem] -> Theorem 2.1.3 (Strong Duality), p. 84

Theorem 2.1.3 needs both (2.1) and (2.2) feasible. Why are they, in the setting of Theorem 7.1.1?

**Student:** The theorem talks about $z^*$ and "an optimal solution" at which the constraint binds, so the original primal has an optimal solution, hence is feasible and bounded. Then the dual is feasible too... hmm, how do I know?

**Tutor:** Which part of the theorem names $\alpha$? Where does a shadow price come from?

**Student:** $\alpha$ is the absolute value of the constraint's dual variable at optimality, so an optimal dual $\boldsymbol{\pi}^*$ is assumed to exist; that's the one I use. With $\boldsymbol{\pi}^*$ dual feasible and $\mathbf{x}^*$ primal feasible, Theorem 2.1.3 (or Corollary 2.1.4) gives $\mathbf{c}\cdot\mathbf{x}^*=\mathbf{b}\cdot\boldsymbol{\pi}^*=z^*$.

**Tutor:** Right. Last link: $\alpha$ is $|\pi_i^*|$. In (2.2), what sign does $\pi_i^*$ have, and what does that give you?

**Student:** $\boldsymbol{\pi}\ge\mathbf{0}$ in (2.2), so $\alpha=\pi_i^*$. Then $z^{\ominus}(\epsilon)\ge z^*+\alpha\epsilon$, i.e. $z^{\ominus}(\epsilon)-z^*\ge\alpha\epsilon\ge0$, so $\left|z^{\ominus}(\epsilon)-z^*\right|\ge\alpha\epsilon$.

**Tutor:** That is the whole argument. Two checks. First: which step would have used something special about your example, and does your proof rely on it? Second: on an exam, how would you check the inequality by hand?

**Student:** Nothing in the proof used the numbers; the example only showed the bound can be strict ($\epsilon=2$: change $3>2$) and tight ($\epsilon=1$: change $1$). Hand check: in the example $\pi_1^*=1$ (dual $\max 2\pi_1-3\pi_2$, $\pi_1-\pi_2\le1$, $\pi_1\le2$ gives $\pi^*=(1,0)$, value 2), and $5\ge2+2\cdot1$. Lesson: tightening keeps the old dual feasible, so weak duality turns the shadow price into a guaranteed lower bound on the loss.

**Tutor:** Your solution, assembled:

**Claim** (Theorem 7.1.1, tightened case, intended reading; the book prints $z^{\oplus}$ here by misprint). Let $z^*$ be the optimal value of (2.1), $\min\mathbf{c}\cdot\mathbf{x}$ s.t. $A\mathbf{x}\ge\mathbf{b}$, $\mathbf{x}\ge\mathbf{0}$; let constraint $i$ be binding at an optimal $\mathbf{x}^*$, let $\boldsymbol{\pi}^*$ be an optimal solution of the dual (2.2), $\alpha=|\pi_i^*|$, and $z^{\ominus}(\epsilon)$ the optimal value with $b_i$ replaced by $b_i+\epsilon$, $\epsilon>0$. Then $\left|z^{\ominus}(\epsilon)-z^*\right|\ge\alpha\epsilon$.

**Proof.**
1. The tightened primal is $\min\mathbf{c}\cdot\mathbf{x}$ s.t. $A\mathbf{x}\ge\mathbf{b}+\epsilon\mathbf{e}_i$, $\mathbf{x}\ge\mathbf{0}$; its dual is $\max(\mathbf{b}+\epsilon\mathbf{e}_i)\cdot\boldsymbol{\pi}$ s.t. $\boldsymbol{\pi}^TA\le\mathbf{c}$, $\boldsymbol{\pi}\ge\mathbf{0}$. The dual feasible region is unchanged, so $\boldsymbol{\pi}^*$ is feasible for it.
2. If the tightened primal is infeasible, $z^{\ominus}(\epsilon)=+\infty$ and the claim holds. Otherwise, by weak duality (Theorem 2.1.1) every feasible $\mathbf{x}$ satisfies $\mathbf{c}\cdot\mathbf{x}\ge(\mathbf{b}+\epsilon\mathbf{e}_i)\cdot\boldsymbol{\pi}^*$; taking the minimum, $z^{\ominus}(\epsilon)\ge\mathbf{b}\cdot\boldsymbol{\pi}^*+\epsilon\pi_i^*$.
3. $\mathbf{x}^*$ and $\boldsymbol{\pi}^*$ are feasible and optimal for (2.1), (2.2), so by strong duality (Theorem 2.1.3) $\mathbf{b}\cdot\boldsymbol{\pi}^*=z^*$.
4. Since $\boldsymbol{\pi}\ge\mathbf{0}$ in (2.2), $\alpha=\pi_i^*$. Hence $z^{\ominus}(\epsilon)-z^*\ge\alpha\epsilon\ge0$, and so $\left|z^{\ominus}(\epsilon)-z^*\right|\ge\alpha\epsilon$. $\blacksquare$

*Check:* $\min x_1+2x_2$, $x_1+x_2\ge2$, $-x_1\ge-3$, $\mathbf{x}\ge\mathbf{0}$: $z^*=2$, $\boldsymbol{\pi}^*=(1,0)$; $z^{\ominus}(1)=3$ (equality), $z^{\ominus}(2)=5>4$ (strict).

**Key idea:** tightening a primal constraint leaves the old optimal dual feasible, so weak duality bounds the new value below by $z^*+\alpha\epsilon$. Used: Theorem 7.1.1 (intended reading), Theorems 2.1.1 and 2.1.3.
