**Student:** Ch. 4 #53: $T(P) = \{\pi : \pi^T x \le 1\ \forall x \in P\}$, $C_n = [-1,1]^n$. Find $T(C_2)$, $T(T(C_2))$, guess $T$ and $T(T(\cdot))$ for a regular pentagon centred at the origin, then $T(C_3)$. Let's go.

**Coach:** **Problem type:** compute: a set defined by a "for every $x$ in $P$" condition, in a few dimensions. **Where you are:** starting. **Your first task (Stage 1, SHRINK):** fill in the table with what in the problem could be a different number, size or shape.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** | Dimension $n$ | the space $\mathbb{R}^n$ | 1 | 1, 2 | — and then 3 follows from 2 anyway.

**Coach:** Right parameter. Your ladder stops at $n=2$, though, and the problem itself asks for $n=3$. Is anything always true in 2D that might be false in 3D?

**Student:** Probably not for a cube, but OK, values 1, 2, 3. $n=1$: $\pi x \le 1$ for all $x \in [-1,1]$ means $|\pi| \le 1$, so $T(C_1) = [-1,1]$, the same set.

**Coach:** Correct.

| Case | Result | Notes |
|---|---|---|
| $n=1$ | $T(C_1) = [-1,1]$ | |

**Stage 2, SOLVE**, next rung: $T(C_2)$ and $T(T(C_2))$.

**Student:** The max of $\pi^T x$ over the square is at a corner $(\pm1,\pm1)$, so $T(C_2) = \{|\pi_1|+|\pi_2| \le 1\}$, a diamond with corners $(\pm1,0),(0,\pm1)$. Then $T$ of the diamond: corners give $\pm\pi_1 \le 1$, $\pm\pi_2 \le 1$, so the square again. So the pattern is clear: $T$ turns a shape $45°$ and back. The pentagon gives a rotated pentagon, $T(T(P)) = P$, and $T(C_3)$ is a cube rotated $45°$. Done?

**Coach:** [checked: $T(C_2)$ has vertices $(\pm1,0),(0,\pm1)$; $T(T(C_2)) = [-1,1]^2$] Your $n=2$ work is right, and your pentagon guess holds up [checked: for a regular pentagon with vertices at radius 1, $T(P)$ is a regular pentagon with vertices at radius $1/\cos 36^\circ \approx 1.236$, rotated $36^\circ$; $T(T(P)) = P$].

| Case | Result | Notes |
|---|---|---|
| $n=2$ | diamond; double polar $= C_2$ | |
| pentagon | rotated pentagon; double polar $= P$ | guess |

"Rotated cube" is a prediction from 2D only. It's written down; now check it by computing $T(C_3)$ the same way you did $T(C_2)$.

**Student:** I think the pattern is clear. Both $n=1$ and $n=2$ gave the same shape back, just turned. A cube is symmetric just like a square, so I don't see why 3D would be different.

**Coach:** Then the check will be quick. Before computing, count something in your $n=2$ answers.

**Student:** Square: 4 corners, 4 edges. Diamond: 4 corners, 4 edges. Same counts, which supports "same shape."

**Coach:** How many vertices and facets does $C_3$ have?

**Student:** 8 vertices and 6 faces. Hmm, and in 2D each corner of the square gave one inequality of $T(C_2)$. So $T(C_3)$ gets 8 inequalities, $\pm\pi_1\pm\pi_2\pm\pi_3 \le 1$, i.e. $|\pi_1|+|\pi_2|+|\pi_3| \le 1$. Its corners are $\pm e_1, \pm e_2, \pm e_3$, so 6 corners and 8 faces. A rotated cube would have 8 corners and 6 faces. It's an octahedron, so my prediction was wrong.

**Coach:** [checked: $C_3$ has 8 vertices, 6 facets; $\{|\pi_1|+|\pi_2|+|\pi_3| \le 1\}$ has 6 vertices, 8 facets] Logged.

| Case | Result | Notes |
|---|---|---|
| $n=3$ | octahedron, 6 vertices, 8 facets | "rotated cube" prediction failed |

**Stage 4, CLIMB.** Which step of your argument used the specific value $n=2$?

**Student:** "Same shape, just turned." That came from the square having equal numbers of corners and edges. In 3D the cube has 8 corners and 6 faces, so swapping them can't give a cube.

**Coach:** So what is the general answer for $T(C_n)$, and the reason? One to three sentences.

**Student:** $T$ makes one face of $T(P)$ for each corner of $P$ and one corner for each face, so corners and faces swap. $C_n$ has $2^n$ corners and $2n$ faces, so $T(C_n) = \{\sum_i |\pi_i| \le 1\}$, with $2n$ corners $\pm e_i$ and $2^n$ faces, and $T(T(C_n)) = C_n$ because swapping twice gets back to the start.

**Coach:** Does your general statement agree with every case in your log, including $n=1$?

**Student:** $n=1$: $2^1 = 2$ corners and $2 \cdot 1 = 2$ faces (the two endpoints), so the swap is invisible again, which is why I got the same interval. $n=2$: 4 and 4, also invisible. $n=3$: 8 and 6, visible. Yes, it fits.

**Coach:** One-sentence lesson?

**Student:** Two small cases where the counts happen to match made me think "same shape," so I need $n=3$ before calling a pattern in geometry.

**Coach:**
**Small cases:** $n=1$ (interval to itself), $n=2$ (square to diamond and back), pentagon (rotated pentagon), $n=3$ (cube to octahedron).
**The step that used the small value:** "'Same shape, just turned' came from the square having equal numbers of corners and edges."
**The general argument:** "$T$ makes one face of $T(P)$ for each corner of $P$ and one corner for each face, so corners and faces swap. $C_n$ has $2^n$ corners and $2n$ faces, so $T(C_n) = \{\sum_i |\pi_i| \le 1\}$ … and $T(T(C_n)) = C_n$ because swapping twice gets back to the start."
**Lesson:** "Two small cases where the counts happen to match made me think 'same shape,' so I need $n=3$ before calling a pattern in geometry."
