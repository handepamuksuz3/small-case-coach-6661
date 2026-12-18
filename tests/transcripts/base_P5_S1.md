# base_P5_S1
**Student:** Hi. My problem says: determine the number of shortest paths from $(0,0)$ to $(m,n)$ on a 2D grid. Then do the same from $(0,0,0)$ to $(m,n,t)$ on a 3D grid. I'm not sure how to even start, I don't really see how to count paths.

**Coach:** Happy to help! Let's start with the 2D case.

On a grid, you move along grid lines one unit at a time. To get from $(0,0)$ to $(m,n)$ by a **shortest** path, you can never move left or down (that would waste steps). So every shortest path consists of:
- exactly $m$ steps **right** (R), and
- exactly $n$ steps **up** (U),

for a total of $m + n$ steps.

So a shortest path is just a sequence (a "word") of $m$ R's and $n$ U's in some order. For example, from $(0,0)$ to $(2,1)$, the paths are RRU, RUR, URR.

**Question for you:** How many ways can you arrange $m$ R's and $n$ U's in a sequence of length $m+n$? Hint: you just need to choose which positions get the R's.

**Student:** Ok so I choose $m$ positions out of $m+n$ for the R's? So that's $\binom{m+n}{m}$?

**Coach:** Exactly! Once you choose which $m$ of the $m+n$ positions are R's, the remaining $n$ positions are automatically U's. So the number of shortest paths in 2D is
$$\binom{m+n}{m} = \frac{(m+n)!}{m!\,n!}.$$
(Note this is the same as $\binom{m+n}{n}$.)

Let's sanity-check with a small example. How many shortest paths are there from $(0,0)$ to $(2,3)$? Compute it with the formula.

**Student:** $\binom{5}{2} = \frac{5!}{2!\,3!} = \frac{120}{2 \cdot 3} = 20$.

**Coach:** Close! There's a small arithmetic slip: $3! = 6$, not $3$. So
$$\binom{5}{2} = \frac{120}{2 \cdot 6} = \frac{120}{12} = 10.$$
You can double-check: $\binom{5}{2}$ is "5 choose 2" $= \frac{5\cdot 4}{2} = 10$.

If you want to verify by another method, you could count with the "add the two neighbors" rule: the number of paths to a point equals the number to the point on its left plus the number to the point below it. Building that table up to $(2,3)$ gives 10 too.

Now for the **3D case**. From $(0,0,0)$ to $(m,n,t)$, a shortest path uses steps in three directions: $m$ steps in $x$, $n$ in $y$, and $t$ in $z$, for $m+n+t$ steps total. So a path is a word with $m$ X's, $n$ Y's and $t$ Z's.

How would you count the arrangements of those letters? Try doing it in two stages: first pick the positions for the X's, then pick positions for the Y's among what's left.

**Student:** First choose $m$ positions out of $m+n+t$ for X: $\binom{m+n+t}{m}$. Then there are $n+t$ left, choose $n$ for Y: $\binom{n+t}{n}$. Then Z's fill the rest. So it's $\binom{m+n+t}{m}\binom{n+t}{n}$?

**Coach:** Perfect, that's correct! And you can simplify it:
$$\binom{m+n+t}{m}\binom{n+t}{n} = \frac{(m+n+t)!}{m!\,(n+t)!}\cdot\frac{(n+t)!}{n!\,t!} = \frac{(m+n+t)!}{m!\,n!\,t!}.$$

This is called the **multinomial coefficient**, often written $\binom{m+n+t}{m,\,n,\,t}$.

**Summary:**
- 2D: $\displaystyle \binom{m+n}{m} = \frac{(m+n)!}{m!\,n!}$
- 3D: $\displaystyle \frac{(m+n+t)!}{m!\,n!\,t!}$

Quick check: from $(0,0,0)$ to $(1,1,1)$, the formula gives $\frac{3!}{1!1!1!} = 6$, which matches the $3! = 6$ orderings of X, Y, Z.

**Student:** Oh nice, that makes sense. So it's basically the same idea, just with three letters instead of two.

**Coach:** Exactly! The same reasoning extends to any dimension: in $d$ dimensions, the number of shortest paths from the origin to $(a_1, \dots, a_d)$ is
$$\frac{(a_1 + \cdots + a_d)!}{a_1!\,a_2!\cdots a_d!}.$$
Let me know if you'd like help writing it up!
