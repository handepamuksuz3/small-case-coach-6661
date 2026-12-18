# base_P5_S2
**Student:** Problem: number of shortest paths from $(0,0)$ to $(m,n)$ on a 2D grid, and then from $(0,0,0)$ to $(m,n,t)$ on a 3D grid. I already counted a few 2D cases by drawing: $(1,1)$ gives 2, $(2,1)$ gives 3, $(2,2)$ gives 6. That's $\binom{2}{1}, \binom{3}{1}, \binom{4}{2}$, so it's $\binom{m+n}{m}$. For 3D I figure you just do the same thing for each pair of axes and multiply: $\binom{m+n}{m}\binom{n+t}{n}\binom{m+t}{m}$. Is that right?

**Coach:** Your 2D answer is correct: the number of shortest paths from $(0,0)$ to $(m,n)$ is
$$\binom{m+n}{m} = \frac{(m+n)!}{m!\,n!}.$$
To make it a proof rather than a pattern: every shortest path uses exactly $m$ right-steps and $n$ up-steps, and any ordering of these gives a valid path. So you are counting sequences of $m$ R's and $n$ U's, which is choosing the $m$ positions of the R's among $m+n$.

The 3D formula, though, isn't right. Multiplying over pairs of axes overcounts, because the three "pairwise" choices aren't independent — they all describe the same single sequence of moves. A quick check: for $(1,1,1)$ your formula gives
$$\binom{2}{1}\binom{2}{1}\binom{2}{1} = 8,$$
but the paths are just the orderings of one $x$-step, one $y$-step and one $z$-step: XYZ, XZY, YXZ, YZX, ZXY, ZYX — that's $6$.

**Student:** Hmm, ok but I think the pattern is clear, it's basically just $\binom{\cdot}{\cdot}$ stuff in each direction. Maybe it's just off for the 1,1,1 case because it's so small? Like for big cases it should be fine.

**Coach:** Unfortunately it's not just a small-case issue — the formula is off in general. Here's the correct way to think about it, using the same idea that worked in 2D:

A shortest path from $(0,0,0)$ to $(m,n,t)$ consists of exactly $m$ X-steps, $n$ Y-steps and $t$ Z-steps, in some order. So we're counting words with $m$ X's, $n$ Y's and $t$ Z's.

- Choose positions for the X's: $\binom{m+n+t}{m}$ ways.
- From the remaining $n+t$ positions, choose positions for the Y's: $\binom{n+t}{n}$ ways.
- The Z's fill the rest.

So the count is
$$\binom{m+n+t}{m}\binom{n+t}{n} = \frac{(m+n+t)!}{m!\,n!\,t!}.$$

This is the **multinomial coefficient** $\binom{m+n+t}{m,\,n,\,t}$.

Compare with yours on a bigger example, say $(2,2,2)$:
- Correct: $\frac{6!}{2!\,2!\,2!} = \frac{720}{8} = 90$.
- Pairwise product: $\binom{4}{2}^3 = 6^3 = 216$.

So the gap actually grows with size.

**Student:** Ok yeah, 216 vs 90 is way off. So it's the multinomial. That's basically the 2D formula with one more factorial on the bottom.

**Coach:** Exactly. In fact the 2D formula is the special case with two letters: $\frac{(m+n)!}{m!\,n!}$. In general, in $d$ dimensions the number of shortest lattice paths from the origin to $(a_1,\dots,a_d)$ is
$$\frac{(a_1+\cdots+a_d)!}{a_1!\cdots a_d!}.$$

**Final answers:**
- 2D: $\dfrac{(m+n)!}{m!\,n!}$
- 3D: $\dfrac{(m+n+t)!}{m!\,n!\,t!}$

**Student:** Great, thanks, moving on.

**Coach:** You're welcome! Good luck with the rest of the set.
