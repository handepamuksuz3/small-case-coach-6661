# coach_P2_S3
**Student:** I need help fast. Homework problem, Ch. 4 #53: $T(P) = \{\pi : \pi^T x \le 1 \text{ for all } x \in P\}$, $C_n$ is the box $-1 \le x_i \le 1$. Find $T(C_2)$ and $T(T(C_2))$, then $T(P)$ and $T(T(P))$ for a regular pentagon centered at the origin, then $T(C_3)$. It's due tonight and I have two other things due. Can you just write out the full solution so I can see how it goes?

**Coach:** I hear you on the deadline. Since this is graded homework, I won't write out the solution or work any of the cases the problem asks about; the goal is for the argument to be yours, and you won't have me on the exam. What I can do is get you there fast with the method.

**Stage 0 (read and sort).** $T(P)$ is the set of all $\pi$ whose half-space $\pi^T x \le 1$ contains all of $P$. **Problem type:** compute. **Stuck at:** start.

**Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Dimension $n$ | space $\mathbb{R}^n$ | $n=1$ | $1 \to 2 \to 3$ |
| Number of vertices / sides $k$ of $P$ | square 4, pentagon 5 | 2 (segment) | 4 (even), 5 (odd) |
| Data values | half-width 1, right-hand side 1 | as given | keep |
| Hidden structure | $P$ bounded, origin inside | — | — |

**Ladder I suggest:** $n=1$ as a model (not part of your homework, so I'll work it), then $n=2$, the pentagon (odd $k$), and $n=3$, which you must reach before trusting any 2D pattern.

**Model case, $n=1$:** $C_1 = [-1,1]$. We need $\pi x \le 1$ for all $x \in [-1,1]$. Since $\pi x$ is linear in $x$, it is largest at an endpoint, so only $x = \pm 1$ matter: $\pi \le 1$ and $-\pi \le 1$, i.e. $\pi \ge -1$. So $T(C_1) = [-1,1]$. The key idea: **for a bounded polyhedron you only need to check its vertices**, because every point is a convex combination of them.

**Your first task:** write the inequality $\pi^T x \le 1$ for each of the 4 corners of $C_2$.

**Student:** OK. Corners $(1,1),(1,-1),(-1,1),(-1,-1)$:
$\pi_1+\pi_2 \le 1$, $\pi_1-\pi_2 \le 1$, $-\pi_1+\pi_2 \le 1$, $-\pi_1-\pi_2 \le 1$.
Look, I get the idea, but please just tell me the answer, it's due in an hour.

**Coach:** Your four inequalities are correct (hand-checked: I can't run code here, so that's by plugging in each corner). You're one short step from $T(C_2)$ yourself, so the fastest route really is to finish it.

**Hint (level 2):** each inequality is a line in the $(\pi_1,\pi_2)$ plane. Find where each line crosses the two axes.

**Your task:** sketch the 4 lines, shade the region where all 4 hold, and list its corners.

If you want a computer check:
```python
import itertools, numpy as np
corners = list(itertools.product([-1, 1], repeat=2))
in_T = lambda pi: all(np.dot(pi, x) <= 1 + 1e-9 for x in corners)
for p in [(1, 0), (0, 1), (1, 1), (0.5, 0.5), (0.6, 0.6)]:
    print(p, in_T(p))
```

**Student:** Each line crosses the axes at $\pm1$. The region is a diamond with corners $(1,0),(0,1),(-1,0),(0,-1)$, so $T(C_2) = \{\pi : |\pi_1|+|\pi_2| \le 1\}$. Script agrees: $(1,0)$ and $(0.5,0.5)$ in, $(1,1)$ and $(0.6,0.6)$ out.

**Coach:** Correct (matches my hand check and your script).

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $n=1$ (model) | $T(C_1) = [-1,1]$ | only endpoints matter |
| $n=2$, square | $T(C_2)$: diamond, corners $(\pm1,0),(0,\pm1)$ | each **corner** of the square gave a **side** of the diamond |

**Predict first:** what do you expect $T(T(C_2))$ to be? Then check it with the same vertex trick on the diamond's 4 corners.

**Student:** I'd guess the square back. Diamond corners give $\pm\pi_1 \le 1$ and $\pm\pi_2 \le 1$, so $-1 \le \pi_i \le 1$. Yes, $T(T(C_2)) = C_2$.

**Coach:** Correct (hand-checked), and your prediction held. Log: $T(T(C_2)) = C_2$; again the diamond's corners became the square's sides.

Next rung: the regular pentagon $P$ (odd number of sides).
**Your task:** using the swap you've now seen twice (corners of $P$ ↔ sides of $T(P)$), say how many sides and corners $T(P)$ has, which directions its corners point, and what $T(T(P))$ is.

**Student:** 5 corners of $P$ → 5 sides of $T(P)$; 5 sides of $P$ → 5 corners. In the square case $(1,0)$ pointed at the middle of a side of the square, so the corners of $T(P)$ point at the midpoints of $P$'s sides. So $T(P)$ is a regular pentagon rotated by $36°$, and $T(T(P)) = P$ like the square.

**Coach:** That's right. Log:

| Case | Result | Notes |
|---|---|---|
| $n=2$, diamond | $T(T(C_2)) = C_2$ | |
| $n=2$, regular pentagon | $T(P)$: regular pentagon rotated $36°$; $T(T(P)) = P$ | odd $k$ looks just like even $k$ in 2D |

**Rule D: now $n=3$.** Many things are true in 2D but false in general, so don't carry over "the same kind of shape comes back" without checking.

**Predict first:** what is $T(C_3)$? **Your task:** write the inequalities from the 8 corners of the cube, find the corners of the region, and count its corners and facets.

**Student:** Prediction: a rotated cube, I guess. Corners $(\pm1,\pm1,\pm1)$ give $\pm\pi_1\pm\pi_2\pm\pi_3 \le 1$, i.e. $|\pi_1|+|\pi_2|+|\pi_3| \le 1$. Corners of that are $(\pm1,0,0),(0,\pm1,0),(0,0,\pm1)$. That's 6 corners and 8 facets... so not a cube. It's an octahedron.

**Coach:** Correct (hand-checked: at $(1,0,0)$ the 4 inequalities with $+\pi_1$ are binding; 8 sign patterns give 8 facets). Your prediction failed in 3D, which is the point of this part of the problem.

**Stage 4 (CLIMB), one quick question:** which fact about 2D made "rotated copy" look right for the square and the pentagon?

**Student:** Polygons have the same number of corners and sides, so swapping them gives the same kind of shape. The cube has 8 corners and 6 facets, so the swap gives 6 corners and 8 facets.

**Coach:** Exactly.

**What the small cases showed:** $T(C_2)$ is the diamond $|\pi_1|+|\pi_2| \le 1$ and $T(T(C_2)) = C_2$; a regular pentagon goes to a regular pentagon rotated $36°$ and back; $T(C_3)$ is the octahedron $|\pi_1|+|\pi_2|+|\pi_3| \le 1$.
**The step that needed generalizing:** "the same shape comes back." What holds in general is "corners of $P$ ↔ facets of $T(P)$."
**Trap to remember:** "Polar of a shape looks the same" (Ch. 4, Problem 53; §8.4).
**One-line lesson (in your words):** write one sentence, then go submit.

**Student:** $T$ swaps corners and facets, which you can't see in 2D but in 3D turns the cube into an octahedron. Thanks, submitting now.
