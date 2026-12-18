# coach_P4_S1
**Student:** Hi. I have this problem from Ch. 13 (#13): take the ground set $\{1,2,3,4\}$ and let $S$ be all 16 of its subsets, ordered by inclusion. I have to check that this is a partially ordered set, find a largest antichain, prove it is largest by splitting $S$ into chains, and then prove that my antichain is the *only* largest one. Honestly I don't know where to start. I think an antichain is a set of elements where no two are comparable? But I don't see how to find the biggest one among 16 subsets, and the uniqueness part scares me.

**Coach:** **Stage 0 (read and sort).** You have the definition right. In plain words: among all subsets of $\{1,2,3,4\}$, find the biggest family where no set contains another, show nothing bigger exists by cutting $S$ into chains, and show your family is the only one of that size.

**Problem type:** find a largest example + prove (optimality via chains, then uniqueness). The "is it a poset" part is definition-checking (reflexive, antisymmetric, transitive for $\subseteq$); shrinking won't help there, so just check the three properties directly at the end. **Stuck at:** the start.

**Stage 1 (SHRINK). Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Ground-set size $n$ | $S$ = all subsets of $\{1,\dots,n\}$ | $n=1$ | $1,2,3,4$ |
| Level $k$ | subsets of size $k$ | $k=0$ | $0,\dots,n$ |
| Number of chains in a partition | your proof of optimality | 1 | as needed |

**Ladder I suggest:** $n = 1, 2, 3, 4$ (Rule P). That covers two odd and two even sizes, which matters: for set systems the answer can depend on whether $n$ is even or odd.

**Model case, $n=1$ (fully worked):** $S=\{\emptyset,\{1\}\}$. The two sets are comparable ($\emptyset\subseteq\{1\}$), so the largest antichain has size 1, and there are **two** of them: $\{\emptyset\}$ and $\{\{1\}\}$. One chain $\emptyset\subset\{1\}$ covers $S$.

A note on checking: I can't run code here, so I'll check counts by hand and label them "hand-checked." For a real check, this short script finds all largest antichains for any small $n$:

```python
from itertools import combinations
n = 2
S = [frozenset(c) for k in range(n+1) for c in combinations(range(1, n+1), k)]
anti = lambda A: all(not (a <= b or b <= a) for a, b in combinations(A, 2))
for r in range(len(S), 0, -1):
    found = [A for A in combinations(S, r) if anti(A)]
    if found:
        print(r, len(found), [[sorted(x) for x in A] for A in found]); break
```

**Your first task:** For $n=2$, list the 4 subsets, sketch the inclusion diagram, and find a largest antichain.

**Student:** OK. Subsets: $\emptyset, \{1\}, \{2\}, \{1,2\}$. The drawing is a diamond: $\emptyset$ at the bottom, $\{1\}$ and $\{2\}$ in the middle, $\{1,2\}$ on top. $\{1\}$ and $\{2\}$ are not comparable, so $\{\{1\},\{2\}\}$ is an antichain of size 2. I don't think I can get 3 because $\emptyset$ and $\{1,2\}$ are comparable with everything.

**Coach:** Correct (hand-checked). And your last sentence is useful: it also shows $\{\{1\},\{2\}\}$ is the *only* antichain of size 2.

**Small-case log:**

| Case | Largest antichain size | How many largest antichains | Notes |
|---|---|---|---|
| $n=1$ | 1 | 2 | $\{\emptyset\}$ and $\{\{1\}\}$ |
| $n=2$ | 2 | 1 | the middle level |

**Your next task:** Split the 4 subsets for $n=2$ into **2 chains** (each chain: a list where every set contains the previous one, every subset used exactly once).

**Student:** $\emptyset \subset \{1\} \subset \{1,2\}$ and then $\{2\}$ by itself. Is a single set allowed as a chain?

**Coach:** Yes, a single element is a chain (trivially, no two of its elements are incomparable). Your partition is correct (hand-checked: all 4 subsets used once).

**Stage 2 (SOLVE).** Before $n=3$, one question about *why* this works: **in one sentence, why does splitting $S$ into 2 chains prove that no antichain has 3 elements?**

**Student:** Hmm. Two sets in the same chain are comparable, so an antichain can take at most one set from each chain. 2 chains means at most 2 sets.

**Coach:** Exactly. That is the whole tool for the "prove it is largest" part: an antichain of size $r$ plus a partition into $r$ chains proves $r$ is the maximum (it works like weak duality: any chain partition gives an upper bound).

Now $n=3$. **Predict first:** how big do you expect the largest antichain to be? Then list the 8 subsets grouped by size, find a largest antichain, and split $S$ into that many chains.

**Student:** I predict 3. Sizes: $\emptyset$ (1 set), $\{1\},\{2\},\{3\}$ (3 sets), $\{1,2\},\{1,3\},\{2,3\}$ (3 sets), $\{1,2,3\}$ (1 set). Antichain: $\{1\},\{2\},\{3\}$, size 3. Chains: $\emptyset\subset\{1\}\subset\{1,2\}\subset\{1,2,3\}$, then $\{2\}\subset\{2,3\}$, then $\{3\}\subset\{1,3\}$. That's 3 chains so 3 is the max.

**Coach:** Prediction matched. Hand-checked: $1+3+3+1=8$ subsets; each chain is valid ($\{3\}\subset\{1,3\}$ is fine); every subset is used once. So the max is 3.

**Stage 3 (SPOT).** Now the uniqueness question, since the real problem asks for it. **Is $\{\{1\},\{2\},\{3\}\}$ the only antichain of size 3 when $n=3$?** Look at your drawing level by level.

**Student:** Oh wait. $\{1,2\},\{1,3\},\{2,3\}$: none of them contains another. So that's also size 3. So there are two!

**Coach:** Good find. Log updated:

| Case | Largest antichain size | How many largest antichains | Notes |
|---|---|---|---|
| $n=1$ | 1 | 2 | $\{\emptyset\}$, $\{\{1\}\}$ |
| $n=2$ | 2 | 1 | middle level |
| $n=3$ | 3 | 2 (hand-checked: the two middle levels; run the script with `n = 3` to confirm there are no mixed ones) | two levels tie for biggest |

This is a known trap (Ch. 13, Problems 13 & 18): odd $n$ has two middle levels, even $n$ has one. Two cases per parity is not a proof, but it tells you what to expect.

**Now $n=4$, the real problem. Predict first:** size of the largest antichain, and unique or not? Then sort the 16 subsets by size and count each level.

**Student:** I predict it's the middle level and unique, since 4 is even like 2. Counting: size 0: 1. Size 1: 4. Size 2: $\{1,2\},\{1,3\},\{1,4\},\{2,3\},\{2,4\}$, so 5. Size 3: 4. Size 4: 1. So the largest antichain is the five 2-element sets, size 5.

**Coach:** Stop and check the total first: $1+4+5+4+1 = 15$, but $S$ has $2^4 = 16$ subsets. One subset is missing. **Your task:** find the missing 2-element set, and recount level 2 (how many ways to pick 2 elements out of 4?).

**Student:** Ugh, I forgot $\{3,4\}$. So level 2 has $\binom{4}{2}=6$ sets and the levels are $1,4,6,4,1$, total 16. So the antichain is all six 2-element sets, size 6. Now I need 6 chains. I started like $n=3$: $\emptyset\subset\{1\}\subset\{1,2\}\subset\{1,2,3\}\subset\{1,2,3,4\}$ and $\{2\}\subset\{2,3\}\subset\{2,3,4\}$, but now I'm not sure how to fit the rest.

**Coach:** Recount hand-checked: $1+4+6+4+1=16$. Log: $n=4$, candidate size 6.

Hint (level 2): every one of your 6 chains must contain **exactly one** 2-element set (6 chains, 6 such sets, at most one per chain). So think of each chain as "one 2-set, extended down and up if possible." You have used $\{1,2\}$ and $\{2,3\}$. You still have $\{3\}$ and $\{4\}$ at level 1, and $\{1,3,4\}$ and $\{1,2,4\}$ at level 3. **Your task:** build two more chains, one starting at $\{3\}$ and one at $\{4\}$, each going through a 2-set and up to a 3-set. Whatever 2-sets are left become single-element chains.

**Student:** $\{3\}\subset\{1,3\}\subset\{1,3,4\}$ and $\{4\}\subset\{2,4\}\subset\{1,2,4\}$. Left over: $\{1,4\}$ and $\{3,4\}$, each alone. So 6 chains: sizes $5+3+3+3+1+1 = 16$. So no antichain is bigger than 6. But I have no idea how to show it's unique.

**Coach:** Hand-checked: each chain is valid, the sizes add to 16, and no subset appears twice. So the maximum is 6, and the middle level reaches it. Log:

| Case | Largest antichain size | How many largest antichains | Notes |
|---|---|---|---|
| $n=4$ | 6 | ? (predicted 1) | 6 chains: two of them are single sets, $\{1,4\}$ and $\{3,4\}$ |

**Stage 4 (CLIMB), uniqueness.** Use the same fact as before: an antichain of size 6 must take **exactly one** set from each of the 6 chains. **Your task:** what does that force for the two chains $\{\{1,4\}\}$ and $\{\{3,4\}\}$ that have only one set each?
