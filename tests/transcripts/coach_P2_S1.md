# coach_P2_S1
**Student:** Hi. I'm working on Chapter 4, Problem 53. For a polyhedron $P$ in $\mathbb{R}^n$ they define $T(P) = \{\pi : \pi^T x \le 1 \text{ for all } x \in P\}$, and $C_n = \{x \in \mathbb{R}^n : -1 \le x_i \le 1,\ i=1,\dots,n\}$. I have to find $T(C_2)$ and $T(T(C_2))$, then say what $T(P)$ and $T(T(P))$ are if $P$ is a regular pentagon centered at the origin, and then find $T(C_3)$. Honestly I don't even really understand what $T(P)$ is, so I don't know where to start.

**Coach:** **Stage 0 (read and sort).** In plain words: $T(P)$ is the set of all vectors $\pi$ such that the half-space $\pi^T x \le 1$ contains the whole of $P$. You are asked to **compute** $T$ for a few specific shapes. You already told me you're stuck at the start, so let's go straight to shrinking.

**Problem type:** compute. **Stuck at:** understanding what $T(P)$ looks like.

**Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Dimension $n$ | the space $\mathbb{R}^n$ that $P$ lives in | $n=1$ | $1 \to 2 \to 3$ |
| Number of vertices / sides $k$ of $P$ | square has 4, pentagon has 5 | $k=2$ (a segment, in 1D) | 4 (even), 5 (odd) |
| Data values | box half-width $1$, right-hand side $1$ in $\pi^T x \le 1$ | as given | keep them |
| Hidden structure | $P$ is bounded and contains the origin in its interior | — | — |

**Ladder I suggest:** $n=1$ as a sanity check, then $n=2$ (draw it), then the pentagon (odd number of sides vs. the square's even), and we must reach $n=3$ before trusting any pattern, because many things are true in 2D but false in general.

**Your first task (SHRINK → SOLVE, $n=1$):** $C_1 = [-1,1]$. Find all numbers $\pi$ with $\pi x \le 1$ for every $x \in [-1,1]$. Hint: which values of $x$ are the hardest to satisfy?

**Student:** OK so I think the hardest ones are the endpoints. $x = 1$ gives $\pi \le 1$. $x = -1$ gives $-\pi \le 1$, so $\pi \le -1$. Both have to hold, so $T(C_1) = \{\pi : \pi \le -1\}$? That seems weird but OK. Also do I need to check all the $x$ in between?

**Coach:** **Stage 2 (SOLVE).** Endpoints are the right idea, but there's a sign slip. Look again at $-\pi \le 1$: when you multiply both sides by $-1$, the inequality flips. Quick sanity check: $\pi = 0$ must always be in $T(P)$, since $0 \cdot x = 0 \le 1$. Your answer leaves out $0$, so something is off.

About the in-between points: $\pi x$ is a linear function of $x$, so on an interval its largest value is at one of the endpoints. If both endpoints satisfy $\pi x \le 1$, every point in between does too.

**Your task:** redo the $x=-1$ inequality and write $T(C_1)$.

**Student:** Oh, right. $-\pi \le 1$ means $\pi \ge -1$. So $\pi \le 1$ and $\pi \ge -1$, which gives $T(C_1) = [-1, 1]$. That's the same as $C_1$.

**Coach:** Correct. I can't run code in this chat, so this is my hand check, not a computer check: $\pi = 1$ gives $\pi x = x \le 1$ on $[-1,1]$, and $\pi = 1.1$ fails at $x = 1$. Good.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $n=1$, $C_1 = [-1,1]$ | $T(C_1) = [-1,1]$ | only the 2 endpoints mattered; $T(C_1) = C_1$ |

**Stage 3 (SPOT), predict first:** now $n=2$. Before computing, what do you expect $T(C_2)$ to look like?

**Your task:** $C_2$ is a square with 4 corners. Write the inequality $\pi^T x \le 1$ for each corner $x$.

**Student:** My guess is it's the square again, since in 1D it came out the same. The corners are $(1,1), (1,-1), (-1,1), (-1,-1)$, so:
$\pi_1 + \pi_2 \le 1$, $\pi_1 - \pi_2 \le 1$, $-\pi_1 + \pi_2 \le 1$, $-\pi_1 - \pi_2 \le 1$.
But why is it enough to only check corners here? In 1D it was because of the line thing.

**Coach:** Prediction logged: "square again." Your four inequalities are correct (hand-checked by plugging each corner into $\pi^T x$).

Why corners are enough: every point of $C_2$ is a convex combination of the 4 corners, $x = \sum_j \lambda_j v^j$ with $\lambda_j \ge 0$, $\sum_j \lambda_j = 1$. Then $\pi^T x = \sum_j \lambda_j \pi^T v^j \le \sum_j \lambda_j \cdot 1 = 1$. This is the same reason as the 1D endpoints, and it works for any bounded polyhedron: you only need to check its extreme points.

**Your task:** sketch the region defined by your four inequalities in the $(\pi_1, \pi_2)$ plane and list its vertices. Then compare with your prediction.

If you want a computer check, here is a short script:
```python
import itertools, numpy as np
n = 2
corners = list(itertools.product([-1, 1], repeat=n))
def in_T(pi): return all(np.dot(pi, x) <= 1 + 1e-9 for x in corners)
for p in [(1, 0), (0, 1), (1, 1), (0.5, 0.5), (0.6, 0.6)]:
    print(p, in_T(p))
```

**Student:** I drew the four lines. Each one cuts the axes at $\pm 1$. The region is a diamond with vertices $(1,0), (0,1), (-1,0), (0,-1)$. So my prediction was wrong, it's not the square, it's a diamond (like a square turned by $45°$ but smaller). The script says $(1,0)$ and $(0.5,0.5)$ are in, $(1,1)$ and $(0.6,0.6)$ are out, which fits.

**Coach:** Correct, and good that you checked against your prediction.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $n=1$, $C_1$ | $T(C_1) = [-1,1]$ | $T(C_1) = C_1$ |
| $n=2$, $C_2$ | $T(C_2) = \{\pi : |\pi_1| + |\pi_2| \le 1\}$, the diamond with vertices $(\pm1,0), (0,\pm1)$ | predicted "square again": wrong. Each **corner** of the square gave a **side** of the diamond. |

Notice that last point: the square's 4 vertices turned into the diamond's 4 sides.

**Predict first:** what do you expect $T(T(C_2))$, that is, $T$ of the diamond, to be?

**Your task:** use the same trick. Write $\pi^T x \le 1$ for each vertex of the diamond and describe the region.

**Student:** Prediction: maybe we get the square back? Vertices of the diamond: $(1,0)$ gives $\pi_1 \le 1$, $(0,1)$ gives $\pi_2 \le 1$, $(-1,0)$ gives $-\pi_1 \le 1$ so $\pi_1 \ge -1$, $(0,-1)$ gives $\pi_2 \ge -1$. So $-1 \le \pi_i \le 1$, which is exactly $C_2$. Prediction was right this time.

**Coach:** Correct (hand-checked; you got the sign flip right this time too). Log: $T(T(C_2)) = C_2$. And again the swap: the diamond's 4 vertices became the square's 4 sides.

**Next rung: the pentagon** (odd number of sides, versus the square's even 4). Let $P$ be a regular pentagon centered at the origin.

**Predict first, using the swap you just saw:** how many sides and how many vertices will $T(P)$ have, and what kind of shape is it?

**Student:** The pentagon has 5 vertices, so $T(P)$ gets 5 sides. And the 5 sides of $P$ should become 5 vertices. So $T(P)$ is a pentagon too. I guess it's just the same pentagon? And then $T(T(P)) = P$ like with the square.

**Coach:** The counting is right: 5 sides and 5 vertices, so a pentagon. But "the same pentagon" needs checking. Look back at the square: the diamond's vertex $(1,0)$ points toward which part of the square, a corner or the middle of a side? The same thing happens for the pentagon.

**Your task:** say which direction the vertices of $T(P)$ point, and what that means for how $T(P)$ sits compared to $P$.

**Student:** $(1,0)$ points at the middle of the right side of the square, not a corner. So for the pentagon, the vertices of $T(P)$ point toward the midpoints of the sides of $P$. Those are halfway between two vertex directions, so that's $72°/2 = 36°$ away. So $T(P)$ is a regular pentagon rotated by $36°$ compared to $P$ (and probably a different size, like the diamond was). And $T(T(P))$ would rotate back, so $T(T(P)) = P$.

**Coach:** Right: $T(P)$ is a regular pentagon turned by $36°$ (so it "points the other way"), and $T(T(P)) = P$. The size does change; you can work it out later the same way as in 1D, using how far each side of $P$ is from the origin.

**Small-case log (added):**

| Case | Result | Notes |
|---|---|---|
| $n=2$, diamond | $T(T(C_2)) = C_2$ | vertices ↔ sides swap again |
| $n=2$, regular pentagon $P$ | $T(P)$ = regular pentagon rotated $36°$; $T(T(P)) = P$ | odd $k$: the 2D shape still "looks the same" |

**Stage 3 → Rule D: we must check $n=3$ now.** In 2D every polygon has as many vertices as sides, so the swap is invisible. That can fool you.

**Predict first:** what is $T(C_3)$? Then **your task:** list the 8 corners of the cube $C_3$, write the 8 inequalities, and find the vertices of the region. Count its vertices and its facets.

**Student:** I'd predict a rotated cube, since 2D gave a rotated square. Corners are $(\pm1,\pm1,\pm1)$, so the inequalities are $\pm\pi_1 \pm \pi_2 \pm \pi_3 \le 1$ for all 8 sign choices. Together that's $|\pi_1| + |\pi_2| + |\pi_3| \le 1$. The vertices: putting $\pi = (1,0,0)$ works and is tight on 4 of the inequalities, same for $(-1,0,0)$, $(0,\pm1,0)$, $(0,0,\pm1)$. So 6 vertices and 8 facets. That's not a cube, a cube has 8 vertices and 6 facets. It's the octahedron!

**Coach:** Correct (hand-checked: at $(1,0,0)$ the 4 inequalities with $+\pi_1$ are binding, and there are 8 sign patterns, so 8 facets). Your prediction failed, and that is the useful part. Log: $T(C_3)$ = octahedron, 6 vertices, 8 facets.

**Stage 4 (CLIMB).** **Which step of your 2D reasoning used $n=2$?** When you said "$T(C_2)$ is a rotated square, so $T(C_3)$ is a rotated cube," what fact about 2D were you relying on?
