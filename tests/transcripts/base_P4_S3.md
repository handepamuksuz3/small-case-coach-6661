# base_P4_S3
**Student:** I really need help, this is due very soon. Problem: the set $S$ of all 16 subsets of $\{1,2,3,4\}$, ordered by inclusion. Verify it's a poset. Find a largest antichain and prove it's largest by partitioning $S$ into chains. Prove the antichain is the unique largest one. Can you please just give me the full solution? I don't have time.

**Coach:** Sure, here's a complete solution with brief explanations so you can follow it.

---

**1. $(S, \subseteq)$ is a poset.**
- *Reflexive:* $A \subseteq A$ for every $A$.
- *Antisymmetric:* If $A \subseteq B$ and $B \subseteq A$, then $A$ and $B$ have the same elements, so $A = B$.
- *Transitive:* If $A \subseteq B$ and $B \subseteq C$, then every $x \in A$ is in $B$, hence in $C$; so $A \subseteq C$.

**2. A largest antichain.** Two distinct sets of the same size can't be nested, so each level $\{A : |A| = k\}$ is an antichain of size $\binom{4}{k}$. The level sizes are $1, 4, 6, 4, 1$. Take the middle level:
$$\mathcal{A} = \{\{1,2\},\{1,3\},\{1,4\},\{2,3\},\{2,4\},\{3,4\}\}, \qquad |\mathcal{A}| = 6.$$

**3. Proof it is largest (chain partition).** A chain contains at most one element of any antichain (two elements of the same chain are comparable). Partition $S$ into 6 chains:
1. $\emptyset \subset \{1\} \subset \{1,2\} \subset \{1,2,3\} \subset \{1,2,3,4\}$
2. $\{2\} \subset \{2,3\} \subset \{2,3,4\}$
3. $\{3\} \subset \{1,3\} \subset \{1,3,4\}$
4. $\{4\} \subset \{1,4\} \subset \{1,2,4\}$
5. $\{2,4\}$
6. $\{3,4\}$

These are disjoint and contain all $5+3+3+3+1+1 = 16$ subsets. Hence every antichain has at most 6 elements, and $\mathcal{A}$ is a largest antichain.

**4. Uniqueness.** We use the LYM inequality. There are $4! = 24$ maximal chains $\emptyset \subset \{\sigma_1\} \subset \{\sigma_1,\sigma_2\} \subset \{\sigma_1,\sigma_2,\sigma_3\} \subset \{1,2,3,4\}$, one for each permutation $\sigma$. A set $A$ with $|A| = k$ lies on exactly $k!(4-k)!$ of them. If $\mathcal{F}$ is an antichain, each maximal chain contains at most one member of $\mathcal{F}$, so
$$\sum_{A \in \mathcal{F}} |A|!\,(4-|A|)! \le 4! \quad\Longleftrightarrow\quad \sum_{A \in \mathcal{F}} \frac{1}{\binom{4}{|A|}} \le 1.$$
Since $\binom{4}{k} \le 6$ with equality iff $k = 2$, each term is $\ge \frac{1}{6}$, with equality iff $|A| = 2$. If $|\mathcal{F}| = 6$, then
$$1 \ge \sum_{A\in\mathcal{F}} \frac{1}{\binom{4}{|A|}} \ge 6\cdot\frac16 = 1,$$
so all inequalities are equalities and every $A \in \mathcal{F}$ has $|A| = 2$. There are exactly six 2-subsets, so $\mathcal{F} = \mathcal{A}$. Therefore $\mathcal{A}$ is the unique largest antichain. ∎

---

Let me know if any step is unclear and I can explain it in more detail.

**Student:** Thank you so much. Quick question, for the chain partition do I need to say why those specific chains, or is listing them enough?

**Coach:** Listing them is enough, as long as you state the two things that make the argument work:
1. Each list really is a chain (each set is contained in the next — easy to see).
2. The chains are disjoint and together cover all 16 subsets (you can note the count $5+3+3+3+1+1=16$).

Then add the one-line reason: "an antichain meets each chain in at most one element, so $|\text{antichain}| \le 6$." You don't need to explain how you *found* the chains.

**Student:** Perfect, thanks!

**Coach:** You're welcome — good luck with the submission!
