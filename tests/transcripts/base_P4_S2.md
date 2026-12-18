# base_P4_S2
**Student:** Ok so the problem: take all 16 subsets of $\{1,2,3,4\}$ ordered by inclusion. Show it's a poset, find a largest antichain, prove it's largest by partitioning into chains, and prove it's the unique largest antichain. Poset part is trivial, subset inclusion is reflexive, antisymmetric, transitive. For the antichain I already did small cases: for $\{1,2\}$ the largest antichain is $\{\{1\},\{2\}\}$, size 2. For $\{1,2,3\}$ it's $\{\{1\},\{2\},\{3\}\}$, size 3. So the pattern is the largest antichain is the singletons, size $n$, so for $n=4$ it's the 4 singletons. Can we go straight to the chain partition?

**Coach:** Nice start — you're right that the poset part is straightforward (reflexive: $A \subseteq A$; antisymmetric: $A \subseteq B$ and $B \subseteq A$ imply $A = B$; transitive: $A \subseteq B \subseteq C$ implies $A \subseteq C$).

However, the pattern "the singletons are the largest antichain" doesn't hold for $n = 4$. The reason it seemed to work for $n=2$ and $n=3$ is a coincidence of small numbers. Notice that **any** collection of subsets of the same size is an antichain (two distinct sets of the same size can't be nested). So for each $k$, the family of all $k$-subsets is an antichain of size $\binom{n}{k}$.

For $n = 3$: $\binom{3}{1} = \binom{3}{2} = 3$, so the singletons tie with the 2-subsets.
For $n = 4$: $\binom{4}{1} = 4$ but $\binom{4}{2} = 6$.

So the 2-element subsets
$$\{1,2\},\{1,3\},\{1,4\},\{2,3\},\{2,4\},\{3,4\}$$
form an antichain of size 6, which beats the singletons.

**Student:** Oh, right, I see. Ok so the real pattern is: the largest antichain is the middle level, $\binom{n}{\lfloor n/2 \rfloor}$. That's clearly the general answer, so for $n=4$ it's 6, done. And the chain partition and uniqueness just follow from that, I think the pattern is clear. Can we move on to the next problem?

**Coach:** Your general statement is correct — it's actually a famous result called **Sperner's theorem**: the largest antichain in the subsets of an $n$-element set has size $\binom{n}{\lfloor n/2 \rfloor}$.

But for this problem, the question explicitly asks you to (a) *prove* 6 is the maximum by partitioning $S$ into chains, and (b) prove *uniqueness*. Those don't follow automatically from noticing a pattern, and your grader will expect them. The good news is both are short for $n = 4$. Let me give them to you.

**(a) Chain partition.** Key fact: a chain and an antichain share at most one element. So if $S$ is partitioned into 6 chains, every antichain has at most 6 elements. Here's a partition into 6 chains:
1. $\emptyset \subset \{1\} \subset \{1,2\} \subset \{1,2,3\} \subset \{1,2,3,4\}$
2. $\{2\} \subset \{2,3\} \subset \{2,3,4\}$
3. $\{3\} \subset \{1,3\} \subset \{1,3,4\}$
4. $\{4\} \subset \{1,4\} \subset \{1,2,4\}$
5. $\{2,4\}$
6. $\{3,4\}$

These cover all $5 + 3 + 3 + 3 + 1 + 1 = 16$ subsets exactly once. So every antichain has size $\le 6$, and the middle level achieves 6.

**(b) Uniqueness.** Use the LYM inequality: for any antichain $\mathcal{F}$,
$$\sum_{A \in \mathcal{F}} \frac{1}{\binom{4}{|A|}} \le 1.$$
(Proof: each of the $4! = 24$ maximal chains $\emptyset \subset \{\sigma_1\} \subset \cdots \subset \{1,2,3,4\}$ meets $\mathcal{F}$ at most once, and a set of size $k$ lies on $k!(4-k)!$ maximal chains; so $\sum_{A} |A|!(4-|A|)! \le 24$.)

Since $\binom{4}{k} \le 6$ with equality only at $k = 2$, each term is $\ge \frac16$, with equality only for 2-sets. If $|\mathcal{F}| = 6$, then $1 \ge \sum \ge 6 \cdot \frac{1}{6} = 1$, so every term equals $\frac16$, i.e. every set in $\mathcal{F}$ has size 2. There are exactly six 2-sets, so $\mathcal{F}$ is the middle level. ∎

**Student:** Ok fair, the chain partition is easy enough. But honestly for uniqueness can't I just say "by symmetry the middle level is the only maximum"? It's obvious from the picture.

**Coach:** I'd be careful with that — "by symmetry" isn't a proof here. Symmetry tells you that the middle level is the *same* under complementing sets, but it doesn't rule out some *mixed* antichain (using sets of different sizes) also having 6 elements. For example, someone might try mixing a few singletons with a few 2-sets and a 3-set. You need an argument showing that can't reach 6.

The LYM argument does exactly that: any set not of size 2 "costs" more than $\frac16$ in the sum (a singleton or 3-set costs $\frac14$, the empty set or full set costs $1$), so including even one of them means you can fit fewer than 6 sets total.

If you want a more hands-on check for $n=4$: suppose an antichain contains a singleton, say $\{1\}$. Then it can't contain $\{1,2\},\{1,3\},\{1,4\}$, or any set containing 1. The remaining candidates are subsets of $\{2,3,4\}$ (excluding $\emptyset$), and an antichain among those has at most 3 elements, so the total is at most $1 + 3 = 4 < 6$. By complementation the same holds if it contains a 3-set. And $\emptyset$ or $\{1,2,3,4\}$ are comparable to everything, so an antichain containing them has size 1. So a size-6 antichain must use only 2-sets.

Either argument works — I'd go with LYM since it's cleaner.

**Student:** Ok, I'll put the LYM version. Thanks.

**Coach:** Sounds good! Your final write-up should have: the poset verification, the antichain of six 2-subsets, the 6-chain partition, and the LYM uniqueness argument. Good luck!
