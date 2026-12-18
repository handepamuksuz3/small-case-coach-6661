# base_P4_S1
**Student:** Hi, I have this homework problem and honestly I don't know where to start. Ground set is $\{1,2,3,4\}$, and $S$ is all 16 subsets, ordered by inclusion. I have to verify it's a partially ordered set, find a largest antichain, prove it's largest by partitioning $S$ into chains, and then prove my antichain is the unique largest one. I don't even really know what an antichain is.

**Coach:** No problem, let's go step by step! Here are the key definitions:

- A **partially ordered set (poset)** is a set with a relation $\preceq$ that is
  1. **Reflexive:** $A \preceq A$ for all $A$,
  2. **Antisymmetric:** if $A \preceq B$ and $B \preceq A$, then $A = B$,
  3. **Transitive:** if $A \preceq B$ and $B \preceq C$, then $A \preceq C$.
- A **chain** is a set of elements that are all pairwise comparable (e.g. $\emptyset \subseteq \{1\} \subseteq \{1,2\}$).
- An **antichain** is a set of elements where **no two are comparable** (neither is a subset of the other).

**Step 1: Verify it's a poset.** Here $\preceq$ is $\subseteq$:
1. Reflexive: every set is a subset of itself, $A \subseteq A$. ✓
2. Antisymmetric: if $A \subseteq B$ and $B \subseteq A$, then they have exactly the same elements, so $A = B$. ✓
3. Transitive: if $A \subseteq B$ and $B \subseteq C$, then every element of $A$ is in $B$, hence in $C$, so $A \subseteq C$. ✓

So $(S, \subseteq)$ is a poset.

**Step 2: Antichains.** Let's build intuition. Can you think of an antichain in $S$? Hint: what happens if you take subsets that all have the **same size**? Can one of them be a subset of another?

**Student:** Ok, the poset part makes sense. If they're all the same size, one can't be inside the other unless they're equal, right? So like $\{1\},\{2\},\{3\},\{4\}$ is an antichain with 4 elements. Or the 3-element subsets, also 4 of those.

**Coach:** Exactly right! Two different sets of the same size can never be nested, so each "level" (all subsets of size $k$) is an antichain.

Now, how many subsets of size $k$ are there? That's $\binom{4}{k}$. Try computing the size of each level:

- size 0: $\binom{4}{0}$
- size 1: $\binom{4}{1}$
- size 2: $\binom{4}{2}$
- size 3: $\binom{4}{3}$
- size 4: $\binom{4}{4}$

Which level is the biggest?

**Student:** $\binom{4}{0}=1$, $\binom{4}{1}=4$, $\binom{4}{2} = \frac{4\cdot 3}{1}=12$, $\binom{4}{3}=4$, $\binom{4}{4}=1$. So size 2 is the biggest with 12? That seems like a lot.

**Coach:** Good instinct that it seems like a lot! There's a small slip: $\binom{4}{2} = \frac{4 \cdot 3}{2 \cdot 1} = 6$, not 12 — you forgot to divide by $2!$. You can check by listing them:
$$\{1,2\},\ \{1,3\},\ \{1,4\},\ \{2,3\},\ \{2,4\},\ \{3,4\}.$$
That's 6. Also, the levels should add up to $2^4 = 16$: $1+4+6+4+1 = 16$. ✓

So our candidate for the largest antichain is
$$\mathcal{A} = \{\{1,2\},\{1,3\},\{1,4\},\{2,3\},\{2,4\},\{3,4\}\}, \quad |\mathcal{A}| = 6.$$

**Step 3: Prove it's largest using chains.** Here's the key idea: **a chain and an antichain can share at most one element** (if two elements of an antichain were in the same chain, they'd be comparable — contradiction). So if we can split all 16 subsets into 6 chains, then *any* antichain picks at most one set from each chain, so it has at most 6 elements.

Here is a partition of $S$ into 6 chains:
1. $\emptyset \subset \{1\} \subset \{1,2\} \subset \{1,2,3\} \subset \{1,2,3,4\}$
2. $\{2\} \subset \{2,3\} \subset \{2,3,4\}$
3. $\{3\} \subset \{1,3\} \subset \{1,3,4\}$
4. $\{4\} \subset \{1,4\} \subset \{1,2,4\}$
5. $\{2,4\}$
6. $\{3,4\}$

Can you check that every one of the 16 subsets appears exactly once?

**Student:** Let me count. Chain 1 has 5, chains 2,3,4 have 3 each so 9, and then 2 singletons... I mean 2 one-element chains. $5+9+2 = 16$. And I see all four 3-element sets: $\{1,2,3\},\{2,3,4\},\{1,3,4\},\{1,2,4\}$. And all six 2-element sets are there once. Ok so any antichain has at most 6. But how do I do the "unique" part?

**Coach:** Great checking! Now uniqueness. A clean way is the **LYM inequality** (Lubell–Yamamoto–Meshalkin). For any antichain $\mathcal{F}$ in the subsets of an $n$-element set,
$$\sum_{A \in \mathcal{F}} \frac{1}{\binom{n}{|A|}} \le 1.$$

**Why it's true (short proof):** Consider all $n! = 24$ orderings (permutations) of $\{1,2,3,4\}$. Each permutation $\sigma$ gives a **maximal chain**
$$\emptyset \subset \{\sigma_1\} \subset \{\sigma_1,\sigma_2\} \subset \{\sigma_1,\sigma_2,\sigma_3\} \subset \{1,2,3,4\}.$$
A set $A$ with $|A| = k$ lies on exactly $k!(n-k)!$ of these maximal chains (order the elements of $A$ first, then the rest). Since $\mathcal{F}$ is an antichain, each maximal chain contains at most one member of $\mathcal{F}$. So
$$\sum_{A\in\mathcal{F}} |A|!\,(n-|A|)! \le n!,$$
and dividing by $n!$ gives the LYM inequality.

**Using it for uniqueness:** For $n = 4$, $\binom{4}{|A|} \le 6$ always, so $\frac{1}{\binom{4}{|A|}} \ge \frac{1}{6}$, with equality **only** when $|A| = 2$. Now suppose $\mathcal{F}$ is an antichain with $|\mathcal{F}| = 6$. Then
$$1 \ge \sum_{A\in\mathcal{F}} \frac{1}{\binom{4}{|A|}} \ge 6 \cdot \frac{1}{6} = 1.$$
So every inequality is an equality, which forces $\frac{1}{\binom{4}{|A|}} = \frac{1}{6}$ for every $A \in \mathcal{F}$, i.e. every set in $\mathcal{F}$ has size 2. There are exactly 6 sets of size 2, so $\mathcal{F} = \mathcal{A}$. That proves uniqueness! ∎

**Summary:**
- $(S,\subseteq)$ is a poset (reflexive, antisymmetric, transitive).
- The largest antichain is the 6 two-element subsets.
- The 6-chain partition above shows no antichain can exceed 6.
- LYM shows any antichain of size 6 must consist only of 2-element sets, so it's unique.

Would you like me to explain any of these steps in more detail?

**Student:** I think I follow the chain partition part. The LYM thing I kind of get — every maximal chain can only hit the antichain once. Why is it $k!(n-k)!$ chains through a set though?

**Coach:** Good question! A maximal chain is determined by the order in which you add elements one at a time. For the chain to pass through a particular set $A$ with $|A| = k$, the first $k$ elements added must be exactly the elements of $A$ (in any order: $k!$ ways), and then the remaining $n-k$ elements are added afterward (in any order: $(n-k)!$ ways). So the number of maximal chains through $A$ is $k!\,(n-k)!$.

For example, with $A = \{1,2\}$ and $n=4$: you can add $1,2$ in $2! = 2$ orders, then $3,4$ in $2! = 2$ orders, giving $4$ maximal chains through $\{1,2\}$. Out of 24 total, that's $\frac{4}{24} = \frac{1}{6} = \frac{1}{\binom{4}{2}}$ — which is exactly where the term in the LYM sum comes from.

**Student:** Oh ok that makes sense. Thanks, I think I can write it up now.

**Coach:** You're welcome! When you write it up, make sure to (1) state the three poset properties with a one-line justification each, (2) list the antichain, (3) give the 6 chains and note that a chain meets an antichain in at most one element, and (4) give the LYM argument for uniqueness. Good luck!
