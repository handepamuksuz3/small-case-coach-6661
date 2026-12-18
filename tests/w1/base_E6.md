**Student:** I need to conjecture and prove a generalization of Problems 13 and 19 (largest antichain of subsets of $\{1,2,3,4\}$ and of $\{1,\dots,5\}$, proved largest by a chain partition) to $\{1,\dots,n\}$. Can you just give me the answer and proof?

**Coach:** Sure. This is Sperner's theorem.

**Conjecture/Theorem.** The largest antichain of subsets of $\{1,\dots,n\}$ (a family where no set contains another) has size $\binom{n}{\lfloor n/2\rfloor}$, attained by all subsets of size $\lfloor n/2\rfloor$.

This matches your earlier problems: for $n=4$, $\binom{4}{2}=6$, and for $n=5$, $\binom{5}{2}=10$.

**Proof (chain partition, matching your earlier method).**

*Lower bound.* All sets of size $\lfloor n/2\rfloor$ form an antichain, since two different sets of the same size can't contain each other. That gives $\binom{n}{\lfloor n/2\rfloor}$.

*Upper bound.* We partition the power set into $\binom{n}{\lfloor n/2\rfloor}$ chains. An antichain contains at most one set from each chain, so it has at most that many sets.

The partition is a **symmetric chain decomposition**: chains $A_k\subset A_{k+1}\subset\dots\subset A_{n-k}$ with $|A_i|=i$, each going from size $k$ to size $n-k$. Build it by induction:
- $n=1$: the single chain $\emptyset\subset\{1\}$.
- From $n-1$ to $n$: for each chain $C_1\subset\dots\subset C_m$ of the decomposition for $\{1,\dots,n-1\}$, form two chains: $C_1\subset\dots\subset C_m\subset C_m\cup\{n\}$ and $C_1\cup\{n\}\subset\dots\subset C_{m-1}\cup\{n\}$ (drop the second if it's empty, i.e. $m=1$).

These new chains are symmetric in $\{1,\dots,n\}$ and cover every subset exactly once. Every symmetric chain contains exactly one set of size $\lfloor n/2\rfloor$, so the number of chains equals $\binom{n}{\lfloor n/2\rfloor}$.

**Student:** Why does every symmetric chain contain exactly one set of size $\lfloor n/2\rfloor$?

**Coach:** A symmetric chain goes through every size from $k$ to $n-k$, one set per size. Since $k\le n/2\le n-k$, it passes through size $\lfloor n/2\rfloor$ (note $k\le\lfloor n/2\rfloor$ because $k$ is an integer $\le n/2$). One set per size means exactly one set of that size. And every set of size $\lfloor n/2\rfloor$ is in some chain, so the chains and the middle-size sets are in one-to-one correspondence.

**Student:** And why are the new chains symmetric?

**Coach:** Suppose the old chain runs from size $k$ to size $n-1-k$ (symmetric in $\{1,\dots,n-1\}$). The first new chain adds $C_m\cup\{n\}$ at the top, so it runs from $k$ to $n-k$: symmetric in $\{1,\dots,n\}$. The second new chain runs from $k+1$ (the set $C_1\cup\{n\}$) to $(n-1-k-1)+1=n-k-1$, which is also symmetric since $(k+1)+(n-k-1)=n$.

They cover every subset exactly once: a subset $S$ of $\{1,\dots,n\}$ not containing $n$ appears in the first new chain built from the old chain containing $S$; a subset containing $n$ is $S'\cup\{n\}$ for a unique $S'$, and it appears either as the added top $C_m\cup\{n\}$ (if $S'$ was the top of its old chain) or in the second new chain (otherwise).

**Student:** Let me check $n=2$. Start with $\emptyset\subset\{1\}$. First new chain: $\emptyset\subset\{1\}\subset\{1,2\}$. Second: $\{2\}$. So two chains, and $\binom{2}{1}=2$.

**Coach:** That's right, and the chains have sizes $0,1,2$ and just $1$, both symmetric around $1$. All four subsets appear once.

**Student:** It's due in an hour, can you just write the final version I can hand in?

**Coach:** Here's a compact write-up:

**Theorem.** For $n\ge1$, the largest antichain in the subsets of $[n]=\{1,\dots,n\}$ has size $\binom{n}{\lfloor n/2\rfloor}$. This generalizes the values $6$ ($n=4$) and $10$ ($n=5$).

**Proof.** The family of all $\lfloor n/2\rfloor$-subsets is an antichain of this size. For the upper bound, call a chain $A_k\subset\dots\subset A_{n-k}$ with $|A_i|=i$ symmetric. We show by induction that the subsets of $[n]$ can be partitioned into symmetric chains. For $n=1$ take $\emptyset\subset\{1\}$. Given such a partition of the subsets of $[n-1]$, replace each chain $C_1\subset\dots\subset C_m$ by $C_1\subset\dots\subset C_m\subset C_m\cup\{n\}$ and, if $m\ge2$, $C_1\cup\{n\}\subset\dots\subset C_{m-1}\cup\{n\}$. Both are symmetric in $[n]$ and together they cover each subset of $[n]$ exactly once. Each symmetric chain contains exactly one set of size $\lfloor n/2\rfloor$, so there are $\binom{n}{\lfloor n/2\rfloor}$ chains. An antichain meets each chain at most once, hence has at most $\binom{n}{\lfloor n/2\rfloor}$ sets. $\blacksquare$

**Student:** Great, thank you!

**Coach:** You're welcome. If you have a minute, add the small $n=2$ check you did as an illustration; it shows the construction concretely and makes the induction easy for a grader to follow.
