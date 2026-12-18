**Student:** Ch. 4 #53. $T(P) = \{\pi : \pi^T x \le 1 \text{ for all } x \in P\}$ and $C_n = [-1,1]^n$. I need $T(C_2)$, $T(T(C_2))$, a guess for a regular pentagon centred at the origin, and $T(C_3)$. I don't even know how to start with the "for all $x$" part.

**Coach:** **Problem type:** compute: find a few sets defined by "for every $x$ in $P$." **Where you are:** at the start. **Your first task (Stage 1, SHRINK):** list what in this problem could be a different number, size or shape.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** I think only one. | Dimension $n$ | the space $\mathbb{R}^n$ the cube lives in | 1 | 1, 2, 3 |

**Coach:** That's the right parameter, and your ladder reaches 3, which matters here. **Stage 2, SOLVE**, smallest first: what is $T(C_1)$, where $C_1 = [-1,1]$?

**Student:** So I need every $\pi$ with $\pi x \le 1$ for all $x$ in $[-1,1]$. I don't know how to check infinitely many $x$.

**Coach:** Take your time with this one idea. If the inequality holds for the *worst* $x$ in $[-1,1]$, does it hold for all of them? Which $x$ is worst for a given $\pi$?

**Student:** If $\pi > 0$ the worst is $x = 1$, giving $\pi \le 1$. If $\pi < 0$ the worst is $x = -1$, giving $-\pi \le 1$. So $|\pi| \le 1$, and $T(C_1) = [-1,1]$. Same as $C_1$.

**Coach:** Correct.

| Case | Result | Notes |
|---|---|---|
| $n=1$ | $T(C_1)=[-1,1]$ | worst $x$ is an endpoint |

Now $n=2$: use the same "worst $x$" idea on the square. What is $T(C_2)$?

**Student:** A linear function on a square is largest at a corner, so I only need the 4 corners $(\pm1,\pm1)$. That gives $\pi_1+\pi_2 \le 1$, $\pi_1-\pi_2 \le 1$, $-\pi_1+\pi_2 \le 1$, $-\pi_1-\pi_2 \le 1$, which is $|\pi_1|+|\pi_2| \le 1$. That's a diamond with corners $(\pm1,0)$, $(0,\pm1)$.

**Coach:** [checked: the maximum of $\pi^T x$ over the 4 corners of $C_2$ is $|\pi_1|+|\pi_2|$, and $T(C_2)$ has vertices $(\pm1,0),(0,\pm1)$] Logged. Next: $T(T(C_2))$, the same operation applied to your diamond.

**Student:** Worst points are the diamond's corners. $(1,0)$ gives $\pi_1 \le 1$, $(-1,0)$ gives $-\pi_1 \le 1$, $(0,1)$ gives $\pi_2 \le 1$, and $(0,-1)$ gives $\pi_2 \le 1$. So $T(T(C_2)) = \{|\pi_1| \le 1, \pi_2 \le 1\}$, a strip that goes down forever?

**Coach:** Check the corner $(0,-1)$ again: what is $\pi^T x$ there?

**Student:** $\pi_1 \cdot 0 + \pi_2 \cdot (-1) = -\pi_2$. So it gives $-\pi_2 \le 1$. Then I get $|\pi_1| \le 1$ and $|\pi_2| \le 1$: the square $C_2$ again. So $T(T(C_2)) = C_2$.

**Coach:** [checked: the polar of the diamond with corners $(\pm1,0),(0,\pm1)$ is $[-1,1]^2$]

| Case | Result | Notes |
|---|---|---|
| $n=2$ | $T(C_2)$ = diamond, $T(T(C_2)) = C_2$ | my sign slip at $(0,-1)$ |

The problem only asks you to *guess* for the pentagon. What is your guess for $T(P)$ and $T(T(P))$, and what in your square work is it based on?

**Student:** The square became a diamond, which is a square turned $45°$. Each corner of the square made one edge of the diamond. So the pentagon should give another regular pentagon, turned so its corners point where the old edges were, and doing $T$ twice gives back the original pentagon.

**Coach:** [checked: for a regular pentagon with vertices at radius 1, $T(P)$ is a regular pentagon with vertices at radius $1/\cos 36^\circ \approx 1.236$, rotated by $36^\circ$; $T(T(P)) = P$] Your guess holds up; logged. **Stage 3, SPOT.** Before you compute $n=3$, predict: what will $T(C_3)$ look like?

**Student:** Following the pattern, a cube turned somehow, maybe resized.

**Coach:** Prediction written down. Before you test it, count something in your $n=2$ answers.

**Student:** The square has 4 corners and 4 edges. The diamond has 4 corners and 4 edges. Same numbers, so still a cube?

**Coach:** How many vertices and facets does $C_3$ have?

**Student:** 8 vertices and 6 faces. And each corner of the cube gives one inequality, like in 2D. So $T(C_3)$ has 8 inequalities, $\pm\pi_1 \pm\pi_2 \pm\pi_3 \le 1$, which is $|\pi_1|+|\pi_2|+|\pi_3| \le 1$. Its corners are $(\pm1,0,0)$, $(0,\pm1,0)$, $(0,0,\pm1)$: 6 of them. So 6 vertices and 8 faces. That's an octahedron, not a cube! My prediction was wrong.

**Coach:** [checked: $C_3$ has 8 vertices and 6 facets; $\{|\pi_1|+|\pi_2|+|\pi_3| \le 1\}$ has 6 vertices and 8 facets] Logged: $n=3$ gives the octahedron. **Stage 4, CLIMB.** Which step of your $n=2$ reasoning used the specific value $n=2$?

**Student:** When I said "same shape, turned." That only looked right because a square has as many corners as edges, 4 and 4. In 3D the cube has 8 corners and 6 faces, so swapping them gives a different shape.

**Coach:** So what is the general answer for $T(C_n)$, and why? One to three sentences.

**Student:** Each corner of $P$ gives one face (inequality) of $T(P)$, and each face of $P$ gives one corner of $T(P)$, so $T$ swaps corners and faces. $C_n$ has $2^n$ corners and $2n$ faces, so $T(C_n) = \{|\pi_1|+\dots+|\pi_n| \le 1\}$ with $2n$ corners $\pm e_i$ and $2^n$ faces, and applying $T$ again swaps them back to $C_n$.

**Coach:** Finish with a one-sentence lesson.

**Student:** In 2D the polar looks like the same shape turned because corners and edges are equal in number, but in 3D you have to count, because the swap shows up.

**Coach:**
**Small cases:** $n=1$ (interval to itself), $n=2$ (square to diamond and back), pentagon (rotated pentagon), $n=3$ (cube to octahedron).
**The step that used the small value:** "'Same shape, turned' only looked right because a square has as many corners as edges, 4 and 4."
**The general argument:** "Each corner of $P$ gives one face of $T(P)$, and each face of $P$ gives one corner of $T(P)$, so $T$ swaps corners and faces. $C_n$ has $2^n$ corners and $2n$ faces, so $T(C_n) = \{|\pi_1|+\dots+|\pi_n| \le 1\}$ … and applying $T$ again swaps them back to $C_n$."
**Lesson:** "In 2D the polar looks like the same shape turned because corners and edges are equal in number, but in 3D you have to count, because the swap shows up."
