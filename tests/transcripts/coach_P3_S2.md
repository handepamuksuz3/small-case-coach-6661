# coach_P3_S2
**Student:** Ch. 2 #32: "In 2D you can characterize the optimal solution of an LP as being formed by the least angle between the objective and the side. Find a counterexample to this idea in 3D." I already checked a 2D square, $-1 \le x,y \le 1$ with $c=(1,2)$. The closest normal is $(0,1)$, and $y \le 1$ is binding at the optimum $(1,1)$. So it works. Honestly I'm pretty sure this just extends to 3D, and the "counterexample" is some degenerate trick. What's the trick?

**Coach:** **Stage 0: Read and sort.** The claim: "The constraint $a_i^T x \le b_i$ whose outward normal $a_i$ makes the smallest angle with $c$ (largest $\cos\theta_i = a_i^Tc/(\|a_i\|\|c\|)$) is binding at the optimum." The task is to break it in 3D. That makes it a **disprove / find a counterexample** problem.
**Stuck at:** you've tried one 2D case and expect it to extend.

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $n$ | dimension | $1$ | $1 \to 2 \to 3$ |
| $m$ | number of faces | $n+1$ | polygon; cube; tetrahedron ($m=n+1$) |
| $c$ | objective | nonzero | small integers, not symmetric |
| $a_i, b_i$ | normals and right-hand sides | small integers | tilted, "random-looking" |
| hidden | bounded? redundant constraints? | bounded, no redundant constraints | |

**Ladder I suggest:** $n=1$ is trivial (two normals, $\pm1$). You've done one $n=2$ case, but the square is very symmetric, and Rule V says symmetric data hides general behavior. Next we do one non-symmetric polygon to see *why* the claim holds in 2D. Then we must reach $n=3$.

**Your first task:** For
$$x \ge 0,\quad y \ge 0,\quad x \le 2,\quad x + 3y \le 6, \qquad \max\; 2x + y,$$
list the outward normals with their cosines against $c=(2,1)$, find the optimal vertex, and check the claim.

**Student:** Vertices $(0,0),(2,0),(2,4/3),(0,2)$. Objective $0,4,16/3,2$, so the optimum is $(2,4/3)$.
Normals and cosines: $(-1,0)$: $-2/\sqrt5$; $(0,-1)$: $-1/\sqrt5$; $(1,0)$: $2/\sqrt5\approx0.894$; $(1,3)$: $5/\sqrt{50}\approx0.707$.
The closest is $(1,0)$, and $x\le2$ is binding at the optimum. Holds again.
So the pattern is clear: in any dimension the optimum is on the least-angle face. The only way to break it is to add a redundant constraint, like a far-away plane whose normal is almost $c$. That's the "counterexample." Can we move on?

**Coach:** Your numbers are correct (checked by hand; I can't run code here).

**Small-case log**

| Case | Result | Notes |
|---|---|---|
| $n=2$, square, $c=(1,2)$ | holds | symmetric |
| $n=2$, quadrilateral, $c=(2,1)$ | holds: $(1,0)$ closest, binding at $(2,4/3)$ | |

Two things before we move on.
- **Redundant constraints:** you're right that a redundant constraint breaks the claim, but it breaks it *in 2D too*. So that can't be what the problem means. The claim is about the real sides of the shape. We keep every constraint as a genuine face.
- **Rule D:** you are generalizing from $n=2$ alone. Tovey's warning is that "too many things are true in two dimensions but false in general" (§2.2). We have to look at $n=3$ before deciding anything.

**Your task:** Cube $0 \le x_j \le 1$, $c=(1,2,3)$. **Predict first**, then check.

**Student:** Prediction: holds. Normals $\pm e_j$; the closest is $+e_3$ with $\cos=3/\sqrt{14}\approx0.802$. The optimum is $(1,1,1)$, and $x_3\le1$ is binding. Holds. 
So 2D works and 3D works. I think the pattern is clear. I'd write that the claim is basically true and the book's counterexample has to rely on redundancy.

**Coach:** Correct (checked), and your prediction held. But one cube is one case, and it is the most symmetric polytope there is: its normals are just $\pm e_j$. Three values can fit many patterns (the "law of small numbers"). We need either more cases or a *reason* the pattern must continue. So let's find the reason.

**Stage 3: SPOT, why 2D works.** At an optimal vertex, $c$ lies in the cone of the binding normals. In 2D the normals go around a circle in order. The two binding normals are $c$'s neighbors on that circle, so the closest normal has to be one of them.
**Stage 4 question: which step used $n=2$?** It is "normals on a circle, so the closest one is a neighbor."

In 3D a vertex of a tetrahedron has 3 binding faces. On the sphere of directions, $c$ sits inside a *spherical triangle* whose corners are the 3 binding normals.
**Your task:** Can a 4th point, outside that triangle, be closer to $c$ than all three corners? Sketch it.

**Student:** OK, fine. If the triangle is long and skinny and $c$ is near the middle of a long edge, a point just across that edge is closer than the corners. Let me build one with $c=(0,0,1)$ and all $b_i=1$:
$$a_1=(1,2,1),\ a_2=(1,-2,1),\ a_3=(-1,0,0),\ a_4=(1,0,2).$$
$c = \tfrac12 a_1 + \tfrac12 a_2 + a_3$, so $c$ is in the cone of $a_1,a_2,a_3$. The cosines are $1/\sqrt6\approx0.408$, $0.408$, $0$, and $2/\sqrt5\approx0.894$. So $a_4$ is the closest, and the optimum is where 1, 2, 3 are binding. Done, counterexample!

**Coach:** The idea is right, and $c=\tfrac12a_1+\tfrac12a_2+a_3$ checks out. But I'm not logging it yet. "$c$ is in the cone of $a_1,a_2,a_3$" only proves optimality if constraints 1, 2, 3 actually meet at a *feasible* point.
**Your task:** Solve for the point where constraints 1, 2, 3 are all binding, then test constraint 4 there.

**Student:** $-x=1$ gives $x=-1$. Then $-1+2y+z=1$ and $-1-2y+z=1$, so $y=0$, $z=2$. The point is $(-1,0,2)$. Constraint 4: $-1+2\cdot2=3>1$. It's infeasible. Hmm. So that vertex doesn't exist.

**Coach:** Checked by hand: $(-1,0,2)$ violates constraint 4. It's a failed attempt, which is useful data.

| Case | Result | Notes |
|---|---|---|
| $n=2$, two polygons | hold | |
| $n=3$, cube | holds | symmetric |
| $n=3$, $a_1..a_4$ above | **not valid** | the vertex of faces 1, 2, 3 violates face 4 |

**What went wrong (Rule C, the borderline case $m=n+1$):** For 4 constraints to form a bounded tetrahedron, with every constraint a real face, the four normals must *positively span* $\mathbb{R}^3$. One way to say it: $-a_4$ must lie in the interior of the cone of $a_1,a_2,a_3$. So that cone has to contain **both** $c$ and $-a_4$.
**Your task:** Keep $a_4=(1,0,2)$ and $c=(0,0,1)$. A neat trick is to *define* $a_3$ by $c = a_1+a_2+a_3$. Do that with your $a_1,a_2$, then test whether $-a_4$ is a positive combination of $a_1+a_2$ and $a_3$.

**Student:** $a_3 = c - a_1 - a_2 = (0,0,1)-(2,0,2) = (-2,0,-1)$.
$-a_4=(-1,0,-2) = t(2,0,2)+s(-2,0,-1)$ gives $2t-2s=-1$ and $2t-s=-2$. Subtracting, $s=-1$. Negative. Fails again.

**Coach:** Checked: $s=-1$. Look at it in the $xz$-plane. $a_1+a_2$ points along $(1,1)$, which is $45^\circ$ off vertical toward $+x$. $-a_4=(-1,-2)$ points down and to the left. The cone has to swing from $a_1+a_2$ past straight up ($c$) and on down to $-a_4$, and all of that within less than $180^\circ$. Starting at $45^\circ$ you can't get there.
**Level 2 hint:** make $a_1,a_2$ *steeper* in the $xz$-plane, with more $z$ per unit of $x$. Use a large $y$-component so they still stay far from $c$. **Your task:** try $a_1=(1,3,3)$, $a_2=(1,-3,3)$, set $a_3=c-a_1-a_2$, and redo all the checks: $-a_4$ in the cone, the vertex of faces 1, 2, 3 is feasible, and the cosines.

**Student:** $a_3=(0,0,1)-(2,0,6)=(-2,0,-5)$.
$-a_4=(-1,0,-2)=t(2,0,6)+s(-2,0,-5)$: $2t-2s=-1$ and $6t-5s=-2$, so $t=s-\tfrac12$ and $6s-3-5s=-2$, which gives $s=1$, $t=\tfrac12$. Both positive ✓. So $\tfrac12a_1+\tfrac12a_2+a_3+a_4=0$.
Vertex of faces 1, 2, 3: $y=0$, $x+3z=1$, $-2x-5z=1$, so $z=3$, $x=-8$. Point $(-8,0,3)$. Face 4: $-8+6=-2\le1$ ✓, not binding.
Cosines: $a_1,a_2$: $3/\sqrt{19}\approx0.688$; $a_3$: $-5/\sqrt{29}<0$; $a_4$: $2/\sqrt5\approx0.894$.
So $a_4$ is closest, but the optimum $(-8,0,3)$ has faces 1, 2, 3 binding and not 4.

**Coach:** I checked all of that by hand and it agrees. Since I can't run code, please confirm with:
```python
import numpy as np
from scipy.optimize import linprog
A = np.array([[1,3,3],[1,-3,3],[-2,0,-5],[1,0,2]], float)   # rows = a_i
b = np.ones(4)
c = np.array([0,0,1], float)
r = linprog(-c, A_ub=A, b_ub=b, bounds=[(None, None)]*3)   # linprog minimizes, so use -c
print("status:", r.status, " optimum x =", r.x, " slack b - Ax =", b - A @ r.x)
print("cos(a_i, c):", np.round(A @ c / np.linalg.norm(A, axis=1), 4))
```
It should give the optimum $(-8,0,3)$ with slack $3$ on constraint 4. Constraints 1, 2, 3 have strictly positive multipliers ($c=a_1+a_2+a_3$), so the optimum is unique.

| Case | Result | Notes |
|---|---|---|
| $n=2$, two polygons | hold | |
| $n=3$, cube | holds | symmetric |
| $n=3$, first attempt | not valid | infeasible vertex |
| $n=3$, $a=(1,3,3),(1,-3,3),(-2,0,-5),(1,0,2)$, $b=\mathbf 1$ | **fails**: $a_4$ closest ($0.894$), not binding | long, skinny spherical triangle |

**Closing.**
> **What the small cases showed:** every 2D case and the cube hold; a tilted tetrahedron breaks the claim.
> **The step that needed generalizing:** "normals on a circle, so the closest one is a neighbor of $c$." In 3D, $c$ only has to lie inside a spherical triangle of binding normals.
> **Trap to remember:** "Least angle picks the optimal side" (Ch. 2, Problem 32), and also generalizing from $n=2$ plus one symmetric 3D case.
> **One-line lesson (in your words):** ?

**Last task:** Write the one-line lesson.

**Student:** In 3D, the least-angle face is never what decides the optimum. You need the cone of the binding normals.

**Coach:** Close, but "never" is another over-generalization. Your own log has a 3D case where the least-angle face *is* binding: the cube. The accurate statement is that in 3D it is *not guaranteed*. The right test is always "is $c$ in the cone of the normals that are binding at this vertex?" **Your task:** Rewrite the lesson with "not guaranteed" in place of "never," and you're done.
