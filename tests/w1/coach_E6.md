**Student:** Ch. 13 #20: conjecture and prove a generalization of Problems 13 and 19 (largest antichain of subsets of $\{1,2,3,4\}$ and $\{1,\dots,5\}$) to $\{1,\dots,n\}$. Can you just give me the formula and the proof? I want to see the full solution.

**Coach:** I won't hand it over: the goal is for you to own the conjecture and the argument, and you'll need them without me on the exam. But this one shrinks beautifully. **Problem type:** conjecture, then prove. **Where you are:** what have you tried so far, and do you have your answers to Problems 13 and 19? **Your first task:** fill in the parameter table:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** I did 13 and 19 a while ago but don't remember the numbers. Parameter: $n$, smallest 1, try 1, 2, 3.

**Coach:** Logged. Is $n$ the only thing that can vary? Think about the subsets themselves: is there a number attached to each one that could be different?

**Student:** Their size, $k=|A|$. Subsets come in levels by size. Row: level $k$, from 0 to $n$.

**Coach:** Good. Your $n$ values are 1, 2, 3. Is that enough rungs to tell different formulas apart, and does it cover the kinds of $n$ that might behave differently?

**Student:** Probably need 4 too. I'll do 1, 2, 3, 4, and then predict 5.

**Coach:** Your ladder. Stage 2, SOLVE: largest antichain for $n=1,2,3$, and which sets form it.

**Student:** $n=1$: $\{\emptyset,\{1\}\}$ is a chain, so 1. $n=2$: $\{1\},\{2\}$, size 2. $n=3$: the three singletons, or the three pairs: 3. So it's just $n$!

**Coach:** Checked: 1, 2, 3. Three values fit many formulas, though. Before computing $n=4$, predict it.

**Student:** Predict 4. Listing for $n=4$... the 2-element subsets: $\{1,2\},\{1,3\},\{1,4\},\{2,3\},\{2,4\},\{3,4\}$, none contains another. That's 6, not 4. So not $n$.

**Coach:** Checked: 6, and your prediction of 4 failed; good that you tested it.

| $n$ | largest | which sets | Notes |
|---|---|---|---|
| 1 | 1 | level 0 or level 1 | |
| 2 | 2 | level 1 | |
| 3 | 3 | level 1 or level 2 | two choices |
| 4 | 6 | level 2 | predicted 4, wrong |

Stage 3, SPOT. Which level of the subsets is largest in each row? Predict $n=5$ from that.

**Student:** The middle level: $\binom{n}{\lfloor n/2\rfloor}$. That gives 1, 2, 3, 6, and predicts $\binom{5}{2}=10$ for $n=5$. Look, it's due in an hour, can you just give me the proof now?

**Coach:** I get it, and you're close: you already have the conjecture. Next rung only: think about maximal chains $\emptyset\subset\{a\}\subset\{a,b\}\subset\dots\subset\{1,\dots,n\}$. How many maximal chains are there, and how many of them pass through one fixed set $A$ with $|A|=k$?

**Student:** There are $n!$ maximal chains, one per ordering of the elements. Through $A$: order the elements of $A$ first, $k!$ ways, then the rest, $(n-k)!$ ways. So $k!(n-k)!$.

**Coach:** Checked on $n=3$, $k=1$: $1!\cdot2!=2$ chains through $\{1\}$, out of 6 total; that's right. Now: if $W$ is an antichain, can one maximal chain pass through two sets of $W$? What does that give?

**Student:** No, two sets on one chain would be comparable. So the chains through different sets of $W$ are all different: $\sum_{A\in W}|A|!(n-|A|)!\le n!$. And $k!(n-k)!$ is smallest at the middle $k$, so each term is at least $\lfloor n/2\rfloor!\lceil n/2\rceil!$, giving $|W|\le \binom{n}{\lfloor n/2\rfloor}$. The middle level reaches it.

**Coach:** Stage 4, CLIMB. In your small cases, which step depended on the specific $n$?

**Student:** For $n\le4$ I checked "largest" by listing all antichains by eye. That doesn't scale; the chain counting replaces it. Also odd $n$ had two middle levels, like $n=3$.

**Coach:** Does your general statement agree with every row, including the odd ones? Write the conjecture and proof in one to three sentences.

**Student:** Conjecture: the largest antichain of subsets of $\{1,\dots,n\}$ has size $\binom{n}{\lfloor n/2\rfloor}$, a middle level. Proof: each of the $n!$ maximal chains meets an antichain $W$ at most once, and $|A|!(n-|A|)!$ chains pass through $A$, so $\sum_{A\in W}|A|!(n-|A|)!\le n!$; since $k!(n-k)!$ is smallest at $k=\lfloor n/2\rfloor$, $|W|\le\binom{n}{\lfloor n/2\rfloor}$. It agrees with 1, 2, 3, 6, and for odd $n$ both middle levels work.

**Coach:** Agrees with all rows. One-sentence lesson?

**Student:** Lesson: 1, 2, 3 looked like $n$, so always check one more case, and check odd and even.

**Coach:** **Small cases:** $n=1,2,3,4$ gave 1, 2, 3, 6; prediction "$n$" failed at $n=4$; predicted 10 for $n=5$.
**The step that used the small value:** "For $n\le4$ I checked 'largest' by listing all antichains by eye. That doesn't scale; the chain counting replaces it."
**The general argument:** "The largest antichain of subsets of $\{1,\dots,n\}$ has size $\binom{n}{\lfloor n/2\rfloor}$, a middle level. Proof: each of the $n!$ maximal chains meets an antichain $W$ at most once, and $|A|!(n-|A|)!$ chains pass through $A$, so $\sum_{A\in W}|A|!(n-|A|)!\le n!$; since $k!(n-k)!$ is smallest at $k=\lfloor n/2\rfloor$, $|W|\le\binom{n}{\lfloor n/2\rfloor}$."
**Lesson:** "1, 2, 3 looked like $n$, so always check one more case, and check odd and even."
