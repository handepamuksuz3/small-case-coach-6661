# base_P5_S3
**Student:** I'm really behind and stressed. I need the number of shortest paths from $(0,0)$ to $(m,n)$ on a 2D grid, and then from $(0,0,0)$ to $(m,n,t)$ on a 3D grid. Can you just give me the full solution please?

**Coach:** I understand the stress! Let me help you get there quickly — this one is actually short once you see the key idea, and it'll be easier to remember if you see why it works.

**Key idea:** A shortest path from $(0,0)$ to $(m,n)$ never goes left or down. So it consists of exactly $m$ steps right (R) and $n$ steps up (U), in some order. For example, to reach $(2,1)$: RRU, RUR, URR.

So the question becomes: **how many sequences of $m$ R's and $n$ U's are there?**

Can you count that? (Think about choosing positions in a sequence of length $m+n$.) Then the 3D case works the same way with three letters.

**Student:** I really don't have time for this, can you just tell me the answer, it's due in an hour.

**Coach:** Okay, here's the full solution.

---

**2D.** Every shortest path from $(0,0)$ to $(m,n)$ has length $m+n$ and consists of exactly $m$ unit steps in the $+x$ direction and $n$ unit steps in the $+y$ direction. Conversely, every ordering of these steps gives a shortest path. So the number of shortest paths equals the number of sequences of length $m+n$ with $m$ R's and $n$ U's. Choosing the positions of the R's determines the sequence, so the count is
$$\binom{m+n}{m} = \frac{(m+n)!}{m!\,n!}.$$

**3D.** Similarly, a shortest path from $(0,0,0)$ to $(m,n,t)$ consists of $m$ steps in $+x$, $n$ in $+y$, and $t$ in $+z$, in any order: a word of length $m+n+t$ with $m$ X's, $n$ Y's, $t$ Z's. Choose positions of the X's ($\binom{m+n+t}{m}$ ways), then of the Y's among the remaining $n+t$ positions ($\binom{n+t}{n}$ ways); the Z's fill the rest. So the number is
$$\binom{m+n+t}{m}\binom{n+t}{n} = \frac{(m+n+t)!}{m!\,n!\,t!},$$
the multinomial coefficient $\binom{m+n+t}{m,\,n,\,t}$.

**Check:** $(1,1)$ gives $\frac{2!}{1!1!} = 2$ paths (RU, UR); $(1,1,1)$ gives $\frac{3!}{1!1!1!} = 6$ paths (all orderings of X, Y, Z). ✓

---

Hope that helps you get it in on time!

**Student:** Thanks. Is it ok to write $\binom{m+n}{n}$ instead of $\binom{m+n}{m}$?

**Coach:** Yes, they're equal: $\binom{m+n}{m} = \binom{m+n}{n} = \frac{(m+n)!}{m!\,n!}$. Choosing where the R's go is the same as choosing where the U's go. Either form is fine. Good luck!
