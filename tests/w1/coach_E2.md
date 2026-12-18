**Student:** Ch. 4 #36: prove or disprove that if $P$ is a polyhedron and $t\notin P$, there are infinitely many distinct unit vectors $\pi$ such that, for some $\pi_0$, the hyperplane $\pi\cdot y=\pi_0$ separates $P$ from $t$. I don't really know where to start.

**Coach:** **Problem type:** prove or disprove. In plain words: is there always a whole continuum of directions for a separating hyperplane, or can there be only a few? **Where you are:** not started yet, which is fine. We begin with Stage 1, SHRINK. **Your first task:** list everything in the problem that could be a different number, size or shape:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** I'm not sure what counts. Maybe the dimension $n$? Smallest 1? I'd try 2 because I can draw it.

**Coach:** Dimension is a good first row. Read the statement again: which other objects in it could be chosen differently without changing the question?

**Student:** $P$ and $t$. $P$ could be different polyhedra, like a triangle or a square. And $t$ could be anywhere outside.

**Coach:** Logged. You listed $P$ as a triangle or a square. Is every polyhedron like those? What else could a polyhedron look like?

**Student:** Oh, polyhedra can be unbounded. So $P$ could be a bounded polygon, or something unbounded like a half-plane or a quadrant. Table:

| Parameter | Meaning | Smallest | Try |
|---|---|---|---|
| $n$ | dimension | 1 | 1, 2, 3 |
| shape of $P$ | bounded / unbounded | a point? | triangle, half-plane, quadrant |
| $t$ | the point outside | — | one point next to $P$ |

**Coach:** That is a complete table, and your ladder reaches $n=3$. Stage 2, SOLVE, smallest rung first: in $n=1$, how many unit vectors $\pi$ are there at all?

**Student:** In 1D a unit vector is a number with absolute value 1... so $\pi = 1$ or $\pi=-1$. Two.

**Coach:** Right. Before going on: does that already decide the question in $\mathbb{R}^1$? What do you expect?

**Student:** If there are only two unit vectors in total, there can't be infinitely many separating ones. So it's false in 1D! E.g. $P=[0,\infty)$, $t=-1$.

**Coach:** Checked: in $\mathbb{R}^1$ only $\pi=\pm1$ exist, so the claim fails; for $P=[0,\infty)$, $t=-1$, only one of them, $\pi=1$ with $P$ on the $\ge$ side, works.

| Case | Result | Notes |
|---|---|---|
| $n=1$, $P=[0,\infty)$, $t=-1$ | finitely many $\pi$ | only 2 unit vectors exist |

A sceptic might say $n=1$ is a cheat. Is it false only in 1D? Predict for $n=2$: triangle, half-plane, quadrant. Which give infinitely many directions?

**Student:** Prediction: triangle infinitely many, half-plane and quadrant too, since in 2D there are infinitely many unit vectors. Triangle with $t$ outside: I can tilt the line a bit, yes infinitely many. Half-plane $y_1\ge0$, $t=(-1,0)$: the line $y_1=-0.5$ works, and I can tilt it slightly, like $y_1+0.1y_2=-0.5$, and that still separates. So infinitely many.

**Coach:** Take your time on this one. Check the tilted line on the half-plane: is every point of $P$ really on one side of $y_1+0.1y_2=-0.5$? Try a point of $P$ far away.

**Student:** Take $y=(0,-100)$, which is in $P$. Then $y_1+0.1y_2=-10<-0.5$. And $y=(0,0)$ gives $0>-0.5$. So $P$ is on both sides. My tilted line doesn't separate. Oops.

**Coach:** Right, that slip is useful data. In general: if $\pi$ is not a multiple of the half-plane's normal, what happens to $\pi\cdot y$ as $y$ moves through $P$?

**Student:** $P$ contains the whole line $y_1=0$, and along it $\pi\cdot y=\pi_2 y_2$, which goes to $\pm\infty$ if $\pi_2\ne0$. So no hyperplane can have $P$ on one side unless $\pi_2=0$, so $\pi=(\pm1,0)$, and only $(1,0)$ actually separates. Finitely many again. And the quadrant $y\ge0$ with $t=(-1,-1)$: there $\pi\cdot y$ only goes to $+\infty$ if both $\pi_i\ge0$, so a whole arc of directions works. Infinitely many.

**Coach:** Checked: half-plane, only $\pi=(1,0)$; quadrant, a whole arc of directions works, so infinitely many.

| Case | Result | Notes |
|---|---|---|
| $n=2$, triangle | infinitely many | bounded: tilt freely |
| $n=2$, half-plane, $t=(-1,0)$ | one $\pi$ | first tilt attempt failed far away |
| $n=2$, quadrant, $t=(-1,-1)$ | infinitely many | an arc |

Last rung, $n=3$: predict first, then check a half-space $y_1\ge0$.

**Student:** Predict: only $\pm e_1$, same as the half-plane, because $P$ contains the whole plane $y_1=0$ and any other $\pi$ is unbounded there. Checking: yes, if $\pi_2$ or $\pi_3\ne0$, $\pi\cdot y$ is unbounded both ways on that plane. So only $e_1$.

**Coach:** Checked. Stage 4, CLIMB. Which step of your small-case argument used the specific value or shape?

**Student:** In $n=1$, the step "there are only two unit vectors" used $n=1$. In 2D and 3D, the step "$P$ contains a whole line/plane through which $\pi\cdot y$ is unbounded" used that $P$ was a half-space. The triangle and the quadrant didn't contain a full line.

**Coach:** So what is the general answer for $\mathbb{R}^n$? One to three sentences.

**Student:** The claim is false. In any $\mathbb{R}^n$ take $P$ a half-space $\{y: a\cdot y\ge b\}$ and $t$ outside: any separating $\pi$ must keep $\pi\cdot y$ bounded on $P$, which forces $\pi$ to be a multiple of $a$, so only one unit $\pi$ works (two if you count the sign). In $n=1$ it's even simpler: only two unit vectors exist.

**Coach:** Does that agree with your triangle and quadrant rows? If so, your one-sentence lesson.

**Student:** Yes, those don't contain a line, so they don't contradict it. Lesson: when I draw a polyhedron, I should also try unbounded ones and the smallest dimension, not just a nice bounded polygon.

**Coach:** **Small cases:** $n=1$ (only $\pm1$), 2D triangle (infinitely many), half-plane (one), quadrant (an arc), 3D half-space (one).
**The step that used the small value:** "the step 'there are only two unit vectors' used $n=1$… '$P$ contains a whole line/plane through which $\pi\cdot y$ is unbounded' used that $P$ was a half-space."
**The general argument:** "The claim is false. In any $\mathbb{R}^n$ take $P$ a half-space $\{y: a\cdot y\ge b\}$ and $t$ outside: any separating $\pi$ must keep $\pi\cdot y$ bounded on $P$, which forces $\pi$ to be a multiple of $a$, so only one unit $\pi$ works (two if you count the sign)."
**Lesson:** "When I draw a polyhedron, I should also try unbounded ones and the smallest dimension, not just a nice bounded polygon."
