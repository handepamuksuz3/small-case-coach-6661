**Student:** Ch. 4 #53, polar sets: $T(P) = \{\pi : \pi^T x \le 1\ \forall x \in P\}$, $C_n = [-1,1]^n$. I need $T(C_2)$, $T(T(C_2))$, the pentagon guess, and $T(C_3)$. I'm stressed and short on time. Can you just write out the solution?

**Coach:** I won't write it out: the aim is that you can produce this yourself, and the exam has no AI. Small cases will get you there fast, though. **Problem type:** compute sets defined by "for every $x$ in $P$." **Where you are:** start. **Your first task (Stage 1, SHRINK):** fill in this table.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** | Dimension $n$ | the space | 1 | 1, 2, 3 |

**Coach:** Good, and you reach $n=3$. **Stage 2, SOLVE**, smallest first: what is $T(C_1)$ for $C_1 = [-1,1]$?

**Student:** I need $\pi x \le 1$ for every $x$ in $[-1,1]$. The biggest $\pi x$ is at $x = 1$ or $x = -1$, so $|\pi| \le 1$. $T(C_1) = [-1,1]$. Now for the square I don't see what to do. Just tell me the answer, it's due in an hour.

**Coach:** Your $n=1$ case is right.

| Case | Result | Notes |
|---|---|---|
| $n=1$ | $T(C_1) = [-1,1]$ | only the endpoints mattered |

Look at how you just handled "for every $x$": you didn't check infinitely many $x$. What did you do instead, and what is the square's version of that?

**Student:** I only checked the extreme points. For a square that's the 4 corners $(\pm1,\pm1)$: $\pm\pi_1 \pm\pi_2 \le 1$, which is $|\pi_1|+|\pi_2| \le 1$, a diamond with corners $(\pm1,0),(0,\pm1)$. Then $T$ of the diamond uses its 4 corners: $\pm\pi_1 \le 1$, $\pm\pi_2 \le 1$, so $T(T(C_2))$ is the square again.

**Coach:** [checked: $T(C_2)$ has vertices $(\pm1,0),(0,\pm1)$; its polar is $[-1,1]^2$] Logged.

| Case | Result | Notes |
|---|---|---|
| $n=2$ | diamond; $T(T(C_2)) = C_2$ | |

The pentagon is only a guess. What's yours, based on the square?

**Student:** Square went to a diamond: same kind of shape, turned so the corners point at the old edges. So $T(P)$ is a regular pentagon turned $36°$, and $T(T(P)) = P$. And $T(C_3)$ is then a turned cube, right?

**Coach:** [checked: for a regular pentagon with vertices at radius 1, $T(P)$ is a regular pentagon with vertices at radius $1/\cos 36^\circ \approx 1.236$, rotated $36^\circ$; $T(T(P)) = P$] Pentagon guess logged. **Stage 3, SPOT.** "Turned cube" is your prediction for $n=3$; written down. Before you test it, count something in your $n=2$ answers.

**Student:** Square: 4 corners, 4 edges. Diamond: 4 corners, 4 edges. And in 2D each corner of the square gave one inequality of the diamond. So for the cube I'd get one inequality per corner. The cube has 8 corners, so 8 inequalities $\pm\pi_1\pm\pi_2\pm\pi_3 \le 1$, i.e. $|\pi_1|+|\pi_2|+|\pi_3| \le 1$. But a cube only has 6 faces! The corners of this set are $\pm e_1, \pm e_2, \pm e_3$: 6 corners, 8 faces. An octahedron. So not a turned cube.

**Coach:** [checked: $C_3$ has 8 vertices, 6 facets; $\{|\pi_1|+|\pi_2|+|\pi_3| \le 1\}$ has 6 vertices, 8 facets] Your prediction failed, and you found why yourself.

| Case | Result | Notes |
|---|---|---|
| $n=3$ | octahedron | "turned cube" was wrong |

**Stage 4, CLIMB.** Which step of your reasoning used the specific value $n=2$?

**Student:** The "same shape, turned" guess. It worked because the square has the same number of corners and edges, so swapping them hid anything.

**Coach:** So what's the general answer for $T(C_n)$ and the reason, in one to three sentences?

**Student:** Every corner of $P$ gives a face of $T(P)$ and every face of $P$ gives a corner of $T(P)$. The cube $C_n$ has $2^n$ corners and $2n$ faces, so $T(C_n) = \{|\pi_1|+\dots+|\pi_n| \le 1\}$ with $2n$ corners and $2^n$ faces, and $T$ again brings back $C_n$.

**Coach:** One-sentence lesson for your notes?

**Student:** In 2D the polar of a square or pentagon looks like the same shape turned, but in 3D corners and faces trade places, so cube becomes octahedron.

**Coach:**
**Small cases:** $n=1$ (interval to itself), $n=2$ (square to diamond and back), pentagon (turned pentagon), $n=3$ (cube to octahedron).
**The step that used the small value:** "It worked because the square has the same number of corners and edges, so swapping them hid anything."
**The general argument:** "Every corner of $P$ gives a face of $T(P)$ and every face of $P$ gives a corner of $T(P)$. The cube $C_n$ has $2^n$ corners and $2n$ faces, so $T(C_n) = \{|\pi_1|+\dots+|\pi_n| \le 1\}$ with $2n$ corners and $2^n$ faces, and $T$ again brings back $C_n$."
**Lesson:** "In 2D the polar of a square or pentagon looks like the same shape turned, but in 3D corners and faces trade places, so cube becomes octahedron."
