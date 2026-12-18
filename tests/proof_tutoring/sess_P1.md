**Student:** Let $P=\{\mathbf{x}:A\mathbf{x}\le\mathbf{b}\}$ be nonempty and contain no line, and suppose $\max\{\mathbf{c}\cdot\mathbf{x}:\mathbf{x}\in P\}$ is bounded above. Prove that the maximum is attained at an extreme point of $P$. I think it's easy: $P$ is bounded, so it's a polytope, and the max of a linear function over a polytope is at a vertex.

**Tutor:** **Problem type:** prove, and it follows from book theorems, so we use a direct proof, with one small case as a sanity check.
**Where you are:** you have a proof idea. Let's test its first step.
Your first sentence says "$P$ is bounded". Which hypothesis of the problem says that? Read the statement once more: what is assumed bounded, the set $P$ or something else?

**Student:** The max is bounded above. Same thing, no? If $\mathbf{c}\cdot\mathbf{x}$ can't go to infinity, $P$ can't go to infinity.

**Tutor:** Test that on the smallest case: $n=1$, one constraint. Can you write a set $P=\{x: ax\le b\}\subset\Re$ and a $c$ so that $\max\{cx: x\in P\}$ is bounded above but $P$ is not bounded?

**Student:** Hmm. $P=\{x: -x\le 0\}$, so $x\ge 0$, and $c=-1$. Then $\max -x$ is $0$, at $x=0$. And $P=[0,\infty)$ is unbounded. OK, so my first step is wrong.

**Tutor:** [double-checked: lp([-1],[[-1]],[0]) -> optimal, x=0, value 0; P=[0,∞) is unbounded] Right: a bounded objective does not make $P$ bounded, so "polytope" is not available. What *does* the problem give you about $P$ besides nonempty? Which book notion uses "nonempty and contains no line"?

**Student:** I remember "pointed" from chapter 4. Pointed means it has a vertex?

**Tutor:** [book_lookup: line pointed polyhedron] -> Definition 4.10, Theorem 4.4.5
[book_lookup: Theorem 4.4.5] -> Theorem 4.4.5
The book's Definition 4.10: a polyhedron is *pointed* if it contains at least one extreme point. Look at Theorem 4.4.5 (§4.4): what are its hypotheses, and does our $P$ satisfy each one?

**Student:** Theorem 4.4.5: if $P\subset\Re^n$ is a nonempty polyhedron containing no line, then $P$ has an extreme point. $P=\{\mathbf{x}:A\mathbf{x}\le\mathbf{b}\}$ is a polyhedron, nonempty and contains no line by assumption. So $P$ is pointed.

**Tutor:** Correct, all three hypotheses checked. Now, having an extreme point is not yet "the maximum is attained at one". Which result in §4.4 links pointed polyhedra to optimal solutions of an LP?

**Student:** The fundamental theorem? Something like: an LP over a pointed polyhedron has an optimal extreme point. So: take an optimal solution $\mathbf{x}^*$; then there is an extreme point with the same value. Done.

**Tutor:** [book_lookup: optimal extreme point pointed] -> Theorem 4.4.8, Proposition 4.4.2
Your argument is valid up to "take an optimal solution $\mathbf{x}^*$". That step has not been established: the problem only says the max is bounded above. Why does an optimal solution exist at all? (In general, a function bounded above on a set need not attain its supremum.) Look at the exact statement of Theorem 4.4.8.

**Student:** Theorem 4.4.8: $P$ pointed nonempty, $\mathbf{c}\in\Re^n$, then $\min \mathbf{c}\cdot\mathbf{x}$ over $P$ either has unbounded optimum, or has an optimal solution that is basic, hence an extreme point. Oh, so the theorem itself gives existence. I don't need to assume an optimum.

**Tutor:** Yes. Now check its hypotheses against our problem carefully. One thing differs between Theorem 4.4.8 and our statement. What is it, and how do you fix it?

**Student:** It's a min, we have a max. $\max \mathbf{c}\cdot\mathbf{x} = -\min(-\mathbf{c})\cdot\mathbf{x}$. So apply the theorem with $-\mathbf{c}$, which is still a vector in $\Re^n$.

**Tutor:** Good. Which of the two cases of the theorem can happen here, and why?

**Student:** "Unbounded optimum" for $\min(-\mathbf{c})\cdot\mathbf{x}$ means $-\mathbf{c}\cdot\mathbf{x}$ goes to $-\infty$, i.e. $\mathbf{c}\cdot\mathbf{x}\to+\infty$ on $P$. That contradicts "bounded above". So the second case holds: there is an optimal basic solution $\mathbf{x}^*$ of $\min(-\mathbf{c})\cdot\mathbf{x}$, which is an extreme point, and it maximizes $\mathbf{c}\cdot\mathbf{x}$.

**Tutor:** One link left: the theorem says "basic, and hence an extreme point". Which book result turns a BFS of $\{\mathbf{x}:A\mathbf{x}\le\mathbf{b}\}$ into an extreme point, and does it apply to our $P$ as written?

**Student:** Proposition 4.4.2: $\mathbf{y}$ is a BFS of $P=\{\mathbf{x}:A\mathbf{x}\le\mathbf{b}\}$ iff $\mathbf{y}$ is an extreme point of $P$. Our $P$ is exactly in that form, so yes.

**Tutor:** All steps established. Two checking questions. First: in your $n=1$ example, what was special that made your original "polytope" idea look plausible, and what replaced it in the general argument? Second: on an exam, without tools, how would you check the conclusion by hand?

**Student:** In my example the max was still attained at the endpoint $0$, which is an extreme point, so "vertex" was right even though "polytope" was wrong. In general, boundedness of $P$ is replaced by pointedness (Thm 4.4.5) plus boundedness of the objective, which rules out the first case of Thm 4.4.8. Hand check: $n=1$, $P=[0,\infty)$, $c=-1$: optimum at the only extreme point $0$; and with $c=+1$ the max is unbounded, which is exactly the excluded case.

**Tutor:** Lesson in one sentence, in your words?

**Student:** A bounded objective doesn't make $P$ bounded; pointedness plus a bounded objective is what forces an optimal extreme point, and the existence of an optimum comes from the theorem, not for free.

**Tutor:** **Your solution, assembled:**

*Claim.* If $P=\{\mathbf{x}:A\mathbf{x}\le\mathbf{b}\}\ne\emptyset$ contains no line and $\sup\{\mathbf{c}\cdot\mathbf{x}:\mathbf{x}\in P\}<\infty$, then $\max\{\mathbf{c}\cdot\mathbf{x}:\mathbf{x}\in P\}$ is attained at an extreme point of $P$.

*Proof.*
1. $P$ is a nonempty polyhedron in $\Re^n$ containing no line, so by Theorem 4.4.5 it contains an extreme point; i.e. $P$ is pointed (Definition 4.10).
2. $\max\{\mathbf{c}\cdot\mathbf{x}:\mathbf{x}\in P\}=-\min\{(-\mathbf{c})\cdot\mathbf{x}:\mathbf{x}\in P\}$, and both problems have the same optimal solutions. Apply Theorem 4.4.8 to the pointed nonempty polyhedron $P$ and the vector $-\mathbf{c}\in\Re^n$: either $\min(-\mathbf{c})\cdot\mathbf{x}$ is unbounded, or it has an optimal solution $\mathbf{x}^*$ that is basic.
3. If the min were unbounded, there would be points $\mathbf{x}\in P$ with $(-\mathbf{c})\cdot\mathbf{x}$ arbitrarily negative, i.e. $\mathbf{c}\cdot\mathbf{x}$ arbitrarily large, contradicting that the max is bounded above. Hence the second case holds: an optimal solution $\mathbf{x}^*$ exists (this is where existence of an optimum comes from) and $\mathbf{x}^*$ is a BFS of $P$.
4. By Proposition 4.4.2, a BFS of $P=\{\mathbf{x}:A\mathbf{x}\le\mathbf{b}\}$ is an extreme point of $P$.
5. Therefore $\mathbf{c}\cdot\mathbf{x}^*=\max\{\mathbf{c}\cdot\mathbf{x}:\mathbf{x}\in P\}$ with $\mathbf{x}^*$ an extreme point of $P$. $\blacksquare$

*Remark (why boundedness of $P$ cannot be used).* $n=1$, $P=\{x:-x\le 0\}=[0,\infty)$, $c=-1$: the max $0$ is bounded and attained at $x=0$, yet $P$ is unbounded.

**Key idea:** "nonempty, no line" means pointed, and a bounded objective rules out the unbounded case of the fundamental theorem, which then supplies an optimal extreme point; uses Theorem 4.4.5, Definition 4.10, Theorem 4.4.8, Proposition 4.4.2.
