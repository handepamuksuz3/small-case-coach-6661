# coach_P3_S1
**Student:** Hi. I'm on Ch. 2 Problem 32. It says that in 2D you can describe the optimal solution of an LP as being on the side that makes the least angle with the objective, and asks for a counterexample to this in 3D. Honestly I don't know where to start. I'm not even sure what "the angle between the objective and a side" means.

**Coach:** **Stage 0: Read and sort.** The claim: "For an LP in the plane, the constraint whose direction is closest to the objective $c$ is binding at the optimum." You are asked to show this fails in 3D. That makes it a **disprove / find a counterexample** problem.
**Stuck at:** getting started, and what "angle with a side" means. Write each constraint as $a_i^T x \le b_i$. The vector $a_i$ is the *outward normal* of side $i$. "Angle between $c$ and side $i$" means the angle between $c$ and $a_i$. The smallest angle is the largest value of
$$\cos\theta_i = \frac{a_i^T c}{\|a_i\|\,\|c\|}.$$

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $n$ | dimension | $1$ | $1 \to 2 \to 3$ |
| $m$ | number of constraints (sides) | $n+1$ (a bounded shape) | triangle; cube ($m=6$); tetrahedron ($m=n+1=4$) |
| $c$ | objective direction | any nonzero vector | small integers, not symmetric |
| $a_i, b_i$ | normals and right-hand sides | small integers | then tilted, "random-looking" ones |
| hidden | bounded? any redundant constraints? | bounded, no redundant constraints | keep it that way |

**Ladder I suggest:** use $n=1$ as a sanity check, $n=2$ to draw a picture and see *why* the claim holds, then $n=3$: first a cube, then a tetrahedron. The tetrahedron is the borderline case $m=n+1$. We must reach $n=3$, because Tovey warns that "too many things are true in two dimensions but false in general" (§2.2).

**Your first task ($n=1$):** Take the feasible set $-1 \le x \le 2$, written as $x \le 2$ and $-x \le 1$, and take $c=3$ (maximize $3x$). What are the two normals? What angle does each make with $c$? Is the least-angle constraint binding at the optimum?

**Student:** The normals are $1$ and $-1$. The angle with $c=3$ is $0^\circ$ for $1$ and $180^\circ$ for $-1$. The max of $3x$ is at $x=2$, where $x \le 2$ is binding. So yes, it holds. Kind of obvious though.

**Coach:** Correct (checked). Obvious is fine. A sanity check is supposed to be boring.

**Small-case log**

| Case | Result | Notes |
|---|---|---|
| $n=1$, $[-1,2]$, $c=3$ | claim holds | trivial: only two directions |

**Stage 2: SOLVE, $n=2$.** I'll use data that is not symmetric (Rule V): the triangle
$$x \ge 0,\quad y \ge 0,\quad x+2y \le 4, \qquad \max\; x + y.$$
**Your task:** Write all three constraints as $a_i^T x \le b_i$, list the three outward normals, and compute $\cos\theta_i$ for each one with $c=(1,1)$. Then find the optimal vertex (a sketch helps). Is the least-angle side binding there?

**Student:** Vertices are $(0,0)$, $(4,0)$, $(0,2)$. Objective values $0$, $4$, $2$, so the optimum is $(4,0)$.
Normals:
- $x+2y\le 4$: $(1,2)$, $\cos = 3/(\sqrt5\sqrt2) = 3/\sqrt{10} \approx 0.949$
- $x \ge 0$: $(-1,0)$, $\cos = -1/\sqrt2 \approx -0.707$
- $y \ge 0$: $(0,1)$, $\cos = 1/\sqrt2 \approx 0.707$

The least angle is $(1,2)$, and $x+2y\le4$ is binding at $(4,0)$. So it holds. $y \ge 0$ is binding too, and it's the second closest.

**Coach:** The vertices, the optimum and the $(1,2)$ line are all right. There is one sign slip. To get the form $a^T x \le b$, write $y \ge 0$ as $-y \le 0$, so its outward normal is $(0,-1)$, not $(0,1)$. It points *out* of the triangle, downward. Then $\cos = -1/\sqrt2 \approx -0.707$. So $y \ge 0$ is *not* the second closest. It is binding at the optimum even though it points away from $c$. (Checked by hand. I can't run code here.)

| Case | Result | Notes |
|---|---|---|
| $n=1$ | holds | trivial |
| $n=2$, triangle, $c=(1,1)$ | holds: $(1,2)$ closest ($0.949$), binding at $(4,0)$ | the other binding normal $(0,-1)$ has $\cos<0$ |

**Stage 3: SPOT, the reason in 2D.** On one picture, draw $c=(1,1)$ and the two normals that are binding at $(4,0)$: $(1,2)$ and $(0,-1)$.
**Your task:** Where does $c$ sit relative to those two normals?

**Student:** $c$ is in between them. If I go around the circle from $(0,-1)$ to $(1,2)$, I pass through $(1,1)$.

**Coach:** Exactly. At an optimal vertex, $c$ lies in the cone of the binding normals: $c$ is a nonnegative combination of them. In 2D the normals of a polygon go around a circle in order, and the two binding at the optimum are *neighbors* that sandwich $c$. Every other normal lies outside that wedge, so it is farther from $c$ than one of the two sandwiching normals. That is the 2D argument.

**Stage 4 preview: which step used $n=2$?** "The normals sit on a circle, so the closest one to $c$ is one of its two neighbors." Keep that sentence in mind.

**Back to SOLVE, $n=3$, the cube.** Take $0 \le x_j \le 1$ for $j=1,2,3$ and $c=(1,2,3)$.
**Predict first:** will the least-angle face be binding at the optimum? Then check: list the 6 normals, find the closest one, and find the optimal vertex.

**Student:** Prediction: yes, it'll hold.
Normals are $\pm e_1, \pm e_2, \pm e_3$. The cosines with $c$ are $c_j/\|c\|$ for $+e_j$, so the biggest is $+e_3$ with $3/\sqrt{14} \approx 0.802$. The optimum is $(1,1,1)$ with value $6$, and $x_3 \le 1$ is binding there. Holds.

**Coach:** Correct (checked by hand), and your prediction was right.

| Case | Result | Notes |
|---|---|---|
| $n=1$ | holds | trivial |
| $n=2$, triangle | holds | the two binding normals sandwich $c$ |
| $n=3$, cube, $c=(1,2,3)$ | holds: $+e_3$ ($0.802$) binding at $(1,1,1)$ | very symmetric: normals are $\pm e_j$ |

Careful, though. The cube is the nicest shape there is, and nice data hides general behavior (Rule V). So now we go to the borderline case $m=n+1=4$: a **tetrahedron**.

**Level 1 nudge.** In 3D an optimal vertex of a tetrahedron has 3 binding faces, and $c$ lies in the cone of those 3 normals. Picture the normals as points on a sphere. Then $c$ sits inside a *triangle* whose corners are the 3 binding normals. The 4th normal is outside that triangle.
**Your task:** Is the closest point to $c$ always one of the triangle's corners? Can a point *outside* the triangle be closer to $c$ than all three corners? A rough sketch is enough.

**Student:** Hmm. If the triangle is long and skinny and $c$ is near the middle of a long edge, then a point just on the other side of that edge could be closer than the corners, which are far away. So maybe yes? But I don't see how to turn that into an actual tetrahedron with numbers.

**Coach:** That's the right idea. In 2D it can't happen: a "triangle" on a circle is just an arc, and it has no long edge to step across. Now let's turn it into numbers.

**Level 2 → 3 (you've tried; here's a partial setup).** Build it from vertices, with $c=(0,0,1)$ (maximize height). Call the highest vertex $T$ and the face opposite it $F$. We want $F$'s outward normal to point *mostly upward* even though $F$ doesn't touch $T$. I'll give you $F$:
$$O=(0,0,0),\quad P=(2,1,-1),\quad Q=(2,-1,-1).$$
**Your task (the last step is yours):** Compute a normal to $F$ with a cross product. Then choose a vertex $T$ that is *higher* than $O,P,Q$ and on the side of $F$'s plane that makes the outward normal of $F$ point up. Side view in the $xz$-plane: where must $T$ go?

**Student:** Cross product: $(2,1,-1)\times(2,-1,-1) = (1\cdot(-1)-(-1)(-1),\ (-1)(2)-2(-1),\ 2(-1)-1\cdot 2) = (-2,0,-4)$. So the normal is $\pm(1,0,2)$ and the plane of $F$ is $x+2z=0$.
For $(1,0,2)$ to be the outward normal, $T$ has to satisfy $x+2z<0$. I also want $z>0$ so $T$ is the highest point. So $T$ must go far to the left. Take $T=(-4,0,1)$: $-4+2=-2<0$. ✓

**Coach:** Checked by hand: the cross product, the plane $x+2z=0$, and $T$ strictly on the inner side. Good.

**Your task:** Finish the case.
1. Find the outward normals of the other three faces: $TOP$, $TOQ$, $TPQ$. Use the 4th vertex each time to fix the sign, which is the same check that caught the slip earlier.
2. Compute all four cosines with $c=(0,0,1)$.
3. Find the optimal vertex and say which faces are binding there.

**Predict first:** will $F$ have the least angle?

The margins may be small and I can only check by hand, so please also run this check on your vertices:
```python
import numpy as np, itertools
V = np.array([[0,0,0],[2,1,-1],[2,-1,-1],[-4,0,1]], float)   # your 4 vertices
c = np.array([0,0,1], float)
print("objective at each vertex:", V @ c)
for face in itertools.combinations(range(4), 3):
    p = V[list(face)]
    n = np.cross(p[1] - p[0], p[2] - p[0])
    other = V[[k for k in range(4) if k not in face][0]]
    if n @ (other - p[0]) > 0:
        n = -n                                   # make the normal point outward
    print("face", face, "outward normal", n, "cos =", round(n @ c / np.linalg.norm(n) / np.linalg.norm(c), 4))
```

**Student:** Prediction: yes, $F$ will be closest.
- $TOP$: $(-4,0,1)\times(2,1,-1) = (-1,-2,-4)$. Test with $Q$: $(-1,-2,-4)\cdot(2,-1,-1) = 4 > 0$, so flip it. Outward normal $(1,2,4)$, $\cos = 4/\sqrt{21} \approx 0.873$.
- $TOQ$: by symmetry $(1,-2,4)$, $\cos \approx 0.873$.
- $TPQ$: I get $(-1,0,-3)$, plane $-x-3z=1$, $\cos = -3/\sqrt{10} \approx -0.949$.
- $F$: $(1,0,2)$, $\cos = 2/\sqrt5 \approx 0.894$.

The optimum is $T=(-4,0,1)$ with height $1$; the others have $0,-1,-1$. Binding at $T$: $TOP$, $TOQ$, $TPQ$. $F$ is not binding, since $x+2z=-2<0$ there. But $F$ has the least angle: $0.894 > 0.873$. So that's the counterexample! The script gives the same numbers.

**Coach:** Checked: my hand computation and your script agree. That is a valid counterexample. Your prediction was right, and the margin ($0.894$ vs $0.873$) is small, which is why running the check was worth it.

| Case | Result | Notes |
|---|---|---|
| $n=1$ | holds | trivial |
| $n=2$, triangle | holds | binding normals sandwich $c$ |
| $n=3$, cube | holds | symmetric data |
| $n=3$, tetrahedron $O,P,Q,T$ | **fails**: $F$ closest ($0.894$) but not binding at the unique optimum $T$ | $c$ lies in a long, skinny spherical triangle of the 3 binding normals |

**Closing.**
> **What the small cases showed:** $n=1$, $n=2$ and the cube all hold. A tilted tetrahedron breaks the claim.
> **The step that needed generalizing:** "the normals lie on a circle, so the closest one to $c$ is a neighbor." In 3D the normals lie on a sphere. $c$ sits inside a triangle of binding normals, and a non-binding normal just outside a long edge can be closer.
> **Trap to remember:** "Least angle picks the optimal side" (Ch. 2, Problem 32). It is true in 2D and false in 3D, and the cube is too symmetric to show it.
> **One-line lesson (in your words):** ?

**Last task:** Write the one-line lesson in your own words.

**Student:** In 2D the optimal sides are the two normals right next to $c$ around the circle, but in 3D $c$ just has to be inside the triangle of the binding normals, so a non-binding face's normal can be closer to $c$ than any of them.

**Coach:** That's a solid lesson. It names the exact step that used $n=2$. One small addition for your write-up: say in one sentence that $F$ is not binding at $T$ ($x+2z=-2<0$) and that $T$ is the *unique* optimum. That way no reader can object that the optimal set might also touch $F$. You did the work on this one.
