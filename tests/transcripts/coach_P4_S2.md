# coach_P4_S2
**Student:** Working on Ch. 13 #13. Ground set $\{1,2,3,4\}$, $S$ = all 16 subsets ordered by inclusion. Show it's a poset, find a largest antichain, prove it's largest with a chain partition, prove it's the unique largest. I already did $n=2$ in my head: subsets $\emptyset,\{1\},\{2\},\{1,2\}$, the largest antichain is the middle level $\{\{1\},\{2\}\}$ and it's obviously unique. So for $n=4$ it's the middle level and it's unique, same reason. I just need help writing the chain partition so I can move on.

**Coach:** **Stage 0 (read and sort).** In plain words: find the biggest family of subsets of $\{1,2,3,4\}$ where no set contains another, prove nothing bigger exists by cutting $S$ into chains, and prove your family is the only one of that size.

**Problem type:** find a largest example + prove (optimality, then uniqueness). The poset part is definition-checking for $\subseteq$ (reflexive, antisymmetric, transitive); shrinking won't help there. **Stuck at:** you have a guess from $n=2$ and want the chain partition.

**Stage 1 (SHRINK). Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Ground-set size $n$ | $S$ = all subsets of $\{1,\dots,n\}$ | $n=1$ | $1,2,3,4$ |
| Level $k$ | subsets of size $k$ | $k=0$ | $0,\dots,n$ |
| Number of chains | size of your partition (upper bound) | 1 | as needed |

**Ladder I suggest:** $n=1,2,3,4$ (Rule P), two odd and two even sizes. One even case ($n=2$) is not enough to conclude anything about $n=4$: for set systems the answer can change with parity.

I can't run code here, so I'll check numbers by hand and say "hand-checked." To verify for real, this script lists all largest antichains for small $n$:

```python
from itertools import combinations
n = 3
S = [frozenset(c) for k in range(n+1) for c in combinations(range(1, n+1), k)]
anti = lambda A: all(not (a <= b or b <= a) for a, b in combinations(A, 2))
for r in range(len(S), 0, -1):
    found = [A for A in combinations(S, r) if anti(A)]
    if found:
        print(r, len(found), [[sorted(x) for x in A] for A in found]); break
```

Your $n=2$ result is correct (hand-checked: $\emptyset$ and $\{1,2\}$ are comparable with everything, so only $\{\{1\},\{2\}\}$ has size 2).

**Your first task:** $n=1$. Find the largest antichain size, and **how many** largest antichains there are.

**Student:** $n=1$: subsets $\emptyset$ and $\{1\}$, comparable, so the max is 1. You can take $\{\emptyset\}$ or $\{\{1\}\}$, so two of them. But that's a degenerate case, there's no real "middle" with two levels. I think the pattern is clear: middle level, unique. Can we just do the $n=4$ chains?

**Coach:** Log first:

| Case | Largest antichain size | How many largest antichains | Notes |
|---|---|---|---|
| $n=1$ | 1 | 2 | $\{\emptyset\}$, $\{\{1\}\}$ |
| $n=2$ | 2 | 1 | middle level |

$n=1$ is not degenerate. It already **contradicts** "always unique": it has two largest antichains. So your claim has one supporting case and one counterexample. Before we touch $n=4$, we need $n=3$, the other odd case (Rule P: both parities).

**Your task:** For $n=3$, list the 8 subsets by size, and find **all** largest antichains.

**Student:** Fine. Sizes: $\emptyset$; $\{1\},\{2\},\{3\}$; $\{1,2\},\{1,3\},\{2,3\}$; $\{1,2,3\}$. Level 1 is an antichain of size 3, and level 2 is too. So two largest antichains. OK so odd $n$: two, even $n$: one. And the max size is just $n$: 1, 2, 3. So for $n=4$ the max is 4 and it's unique. Done.

**Coach:** Hand-checked: levels $1,3,3,1$, total 8; both middle levels are antichains of size 3. (Showing there is no *mixed* antichain of size 3 takes a little more; run the script with `n = 3` to confirm.)

| Case | Largest antichain size | How many largest antichains | Notes |
|---|---|---|---|
| $n=3$ | 3 | 2 | two middle levels tie |

**Stage 3 (SPOT).** You now have two patterns. The parity one matches a known trap for this exact problem family (Ch. 13, Problems 13 & 18), but it is still only a pattern. The other one, "max $= n$," fits $1,2,3$, and three values can fit many formulas (the law of small numbers).

You've already predicted $n=4$: size 4. **Your task:** count the subsets of $\{1,2,3,4\}$ level by level, and compare with your prediction.

**Student:** Level sizes are $\binom{4}{k}$: $1,4,6,4,1$. So the middle level has 6, not 4. Oh. So it's the middle binomial coefficient, $\binom{n}{\lfloor n/2\rfloor}$, not $n$. Fine: so the largest antichain is level 2 with 6 sets, and in general the biggest level is always the largest antichain.

**Coach:** Hand-checked: $1+4+6+4+1=16=2^4$. Prediction 4, actual (at least) 6. Good that you predicted first; that's exactly what caught it.

"The biggest level is always the largest antichain" is again a claim, not yet a proof. For this problem you only need $n=4$, and the problem tells you how: a partition of $S$ into **6 chains** proves no antichain has more than 6, because an antichain takes at most one set from each chain.

**Your task:** Partition the 16 subsets of $\{1,2,3,4\}$ into 6 chains. (Look at how your $n=3$ chains could be arranged; each of the 6 chains must contain exactly one 2-set.)

**Student:** $\emptyset\subset\{1\}\subset\{1,2\}\subset\{1,2,3\}\subset\{1,2,3,4\}$; $\{2\}\subset\{2,3\}\subset\{2,3,4\}$; $\{3\}\subset\{1,3\}\subset\{1,3,4\}$; $\{4\}\subset\{2,4\}\subset\{1,2,4\}$; $\{1,4\}$; $\{3,4\}$. Sizes $5+3+3+3+1+1=16$. So max is 6. And uniqueness: 4 is even, so unique, like $n=2$.

**Coach:** Hand-checked: every chain is valid, every subset appears exactly once, total 16. So the maximum is 6, attained by level 2. Log: $n=4$, size 6.

Uniqueness "because 4 is even" is the same move as before: a pattern from one even case. **Stage 4 (CLIMB).** Your $n=2$ uniqueness argument used a fact specific to $n=2$: $\emptyset$ and $\{1,2\}$ were the only sets outside level 1. That doesn't carry over to $n=4$, so we need a new step.

**Your task:** Take any antichain $A$ with $|A|=6$. What must $A$ do with each of your 6 chains, and what does that force for the two one-set chains?

**Student:** It has to take exactly one set from each chain, since it takes at most one and there are 6 chains. So $\{1,4\}\in A$ and $\{3,4\}\in A$. And then by symmetry it contains all the 2-sets.

**Coach:** Right on the first part. "By symmetry" is the right idea, but make it precise. Hint: if you rename the elements of $\{1,2,3,4\}$ by a permutation and apply it to every set in your 6 chains, do you still get a partition of $S$ into 6 chains? **Your task:** use that to show that **any** given 2-set, say $\{1,2\}$, must be in $A$.

**Student:** A permutation preserves inclusion, so chains map to chains, and it's a bijection on $S$, so the partition stays a partition. Pick a permutation that sends $\{1,4\}$ to $\{1,2\}$ (swap 2 and 4). In the new partition $\{1,2\}$ is a one-set chain, so $A$ must contain it. That works for every 2-set, so $A$ contains all six 2-sets. $|A| = 6$, so $A$ is exactly level 2. Unique. And for the poset part: $X\subseteq X$; $X\subseteq Y$ and $Y\subseteq X$ give $X=Y$; $X\subseteq Y\subseteq Z$ gives $X\subseteq Z$.

**Coach:** That's a complete argument, and it's yours. Check it against the log: for $n=3$, the analogous 3-chain partition has no one-set chain (sizes $4,2,2$), so the argument gives nothing there, which is consistent with $n=3$ having two largest antichains.

**What the small cases showed:** max sizes $1,2,3,6$; number of largest antichains $2,1,2,1$.
**The step that needed generalizing:** "unique" for $n=2$ used that only $\emptyset$ and $\{1,2\}$ lie outside the middle; for $n=4$ it was replaced by "one-set chains are forced, and relabeling makes any 2-set a one-set chain."
**Trap to remember:** $1,2,3$ looked like "max $= n$," and "even $\Rightarrow$ unique" rested on one case; $n=1$ and $n=3$ broke the first guess about uniqueness, and $n=4$ broke "max $= n$."
**One-line lesson (in your words):** …?
