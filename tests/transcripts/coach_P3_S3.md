# coach_P3_S3
**Student:** I have problem set 3 due tonight and I'm out of time. Ch. 2 #32: in 2D the optimal solution of an LP is on the side with the least angle to the objective, and it wants a counterexample in 3D. Can you just give me the counterexample? I'll figure out the explanation myself.

**Coach:** I know the deadline is stressful. Since this is graded homework, I won't give you the counterexample. The goal is for you to own the argument, and there's no AI on the exam. What I can do is get you there fast with the small-case method. I'll coach the method and work only small cases that are *not* the graded question.

**Stage 0: Read and sort.** Write each constraint as $a_i^Tx\le b_i$, with $a_i$ the outward normal. The claim: "the constraint with the largest $\cos\theta_i = a_i^Tc/(\|a_i\|\|c\|)$ is binding at the optimum." You need it to fail in 3D, so this is a **find a counterexample** problem.

**Stage 1: SHRINK.**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $n$ | dimension | $1$ | $1\to2\to3$ |
| $m$ | number of faces | $n+1$ | polygon; cube; tetrahedron ($m=n+1$) |
| $c$ | objective | nonzero | not symmetric |
| $a_i,b_i$ | normals and right-hand sides | small integers | tilted |
| hidden | bounded, no redundant constraints | | |

**Ladder I suggest:** $n=1$, then $n=2$ to see *why* it works, then $n=3$, ending at a tetrahedron (the borderline case $m=n+1$). The 2D picture won't be enough: Tovey warns that "too many things are true in two dimensions but false in general" (§2.2).

**Model case, $n=1$ (worked fully):** $x\le2$, $-x\le1$, $\max 3x$. The normals are $\pm1$, the closest to $c=3$ is $+1$, and the optimum $x=2$ has $x\le2$ binding. It holds, trivially.

**Your first task ($n=2$):** Triangle $x\ge0,\ y\ge0,\ x+y\le2$ with $\max\ x+3y$. List the outward normals and their cosines with $c=(1,3)$, find the optimum, and check the claim.

**Student:** Vertices $(0,0),(2,0),(0,2)$. Values $0,2,6$, so the optimum is $(0,2)$.
Normals: $(-1,0)$: $\cos=-1/\sqrt{10}$; $(0,-1)$: $-3/\sqrt{10}$; $(1,1)$: $4/\sqrt{20}\approx0.894$.
The closest is $(1,1)$, and it's binding at $(0,2)$. Holds.

**Coach:** Correct (checked by hand; I can't run code here).

**Small-case log**

| Case | Result | Notes |
|---|---|---|
| $n=1$ | holds | model case |
| $n=2$, triangle, $c=(1,3)$ | holds: $(1,1)$ closest and binding | other binding normal $(-1,0)$ |

**Stage 3: SPOT.** Draw $c=(1,3)$ and the two normals binding at $(0,2)$: $(-1,0)$ and $(1,1)$.
**Your task:** Where does $c$ sit relative to them? Then **predict:** in 3D, a vertex has 3 binding normals. What changes?

**Student:** $c$ is between $(1,1)$ and $(-1,0)$. In 3D I guess $c$ is inside the three of them somehow. Look, it's due in an hour. Please just tell me the answer.

**Coach:** I can't give the graded part, but this is the shortest route. You're one idea away.

**SPOT, continued.** In 2D the normals lie on a circle, and the two binding ones are $c$'s neighbors, so the closest normal must be one of them. That's the step that used $n=2$. In 3D the normals lie on a sphere, and $c$ sits inside a *triangle* whose corners are the 3 binding normals. A long, skinny triangle can have a point just outside one edge that is closer to $c$ than all three corners.

**Level 2 hint, to build it:** Take $c=(0,0,1)$ (maximize height) and a tetrahedron. Let $T$ be the highest vertex and $F$ the face opposite $T$. You want $F$'s outward normal to point *mostly upward*, even though $F$ doesn't touch $T$.
**Your task:** Pick 3 vertices for $F$ and a vertex $T$ (side view in the $xz$-plane helps). Then compute the outward normal of $F$ and of the three faces through $T$, and compare cosines.

**Student:** OK. $F$: $O=(0,0,0)$, $P=(1,1,-1)$, $Q=(1,-1,-1)$. Normal: $(1,1,-1)\times(1,-1,-1)=(-2,0,-2)$, so $\pm(1,0,1)$, and the plane is $x+z=0$. $T=(-3,0,1)$ gives $-3+1=-2<0$, so the outward normal of $F$ is $(1,0,1)$, $\cos=1/\sqrt2\approx0.707$.
Face $TOP$: $(-3,0,1)\times(1,1,-1)=(-1,-2,-3)$. Testing with $Q$ gives $+4$, so I flip it: $(1,2,3)$, $\cos=3/\sqrt{14}\approx0.802$.
Ugh. $TOP$ is closer than $F$, so it doesn't work.

**Coach:** Checked by hand: $0.707$ vs $0.802$. You're right, this one doesn't work. A failed try still tells us something.

| Case | Result | Notes |
|---|---|---|
| $n=1$, $n=2$ | hold | |
| tetra $O,P,Q$, $T=(-3,0,1)$ | **not a counterexample** | $F$: $0.707$; $TOP$: $0.802$ |

**Nudge:** Which vertices decide how steep $F$'s normal is? And what happens to $F$'s normal if you push $P$ and $Q$ farther out in $x$, keeping their heights?
**Predict first**, then try it. Watch that $T$ stays strictly on the inner side of $F$'s plane.

**Student:** $P$ and $Q$ decide it. Pushing them out flattens $F$, so its normal tips more upward. Try $P=(3,1,-1)$, $Q=(3,-1,-1)$: $(3,1,-1)\times(3,-1,-1)=(-2,0,-6)$, so the normal is $(1,0,3)$ and the plane is $x+3z=0$. $\cos=3/\sqrt{10}\approx0.949$.
$T=(-3,0,1)$ gives $-3+3=0$, so it's *on* the plane. Bad. Move it to $T=(-6,0,1)$: $-6+3=-3<0$ ✓.
$TOP$: $(-6,0,1)\times(3,1,-1)=(-1,-3,-6)$. Testing with $Q$ gives $-3+3+6=6>0$, so flip: $(1,3,6)$, $\cos=6/\sqrt{46}\approx0.885$. $TOQ$ is the same by symmetry. $TPQ$: $(-2,0,-9)$, negative cosine.
The optimum is $T$ with height $1$; the others have $0,-1,-1$. $F$ has $0.949$, the biggest, but it isn't binding at $T$. Counterexample!

**Coach:** I checked every number above by hand and they agree. Good catch on $T$ landing on the plane. Since I can't run code, please confirm before you submit (about 10 seconds):
```python
import numpy as np, itertools
V = np.array([[0,0,0],[3,1,-1],[3,-1,-1],[-6,0,1]], float)   # your 4 vertices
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

| Case | Result | Notes |
|---|---|---|
| $n=1$, $n=2$ | hold | |
| tetra with $P,Q$ at $x=1$ | not a counterexample | $F$ too steep |
| tetra $O,(3,\pm1,-1),(-6,0,1)$ | **fails**: $F$ closest ($0.949$), not binding at the unique optimum $T$ | flattening $F$ was the key move |

**Closing.**
> **What the small cases showed:** $n=1$ and $n=2$ hold. A tilted tetrahedron breaks the claim.
> **The step that needed generalizing:** "normals on a circle, so the closest one is a neighbor of $c$." In 3D $c$ only has to lie inside a spherical triangle of binding normals.
> **Trap to remember:** "Least angle picks the optimal side" (Ch. 2, Problem 32).
> **One-line lesson (in your words):** ?

**Last task:** Write the one-line lesson, then tell me which step of the 2D argument used $n=2$. That sentence is what your write-up needs.

**Student:** Lesson: in 3D the closest face to $c$ doesn't have to touch the optimal vertex, because $c$ only has to be inside the triangle of the three binding normals, not next to them. The 2D step was that the binding normals are the neighbors of $c$ on the circle.

**Coach:** That's exactly it, and it's your argument. For the write-up you need three things: your tetrahedron, the four cosines, and the fact that $T$ is the unique optimum with $F$ slack there ($x+3z=-3<0$). Then add your sentence about the 2D step. Good luck tonight.
