**Student:** Ch. 2 #32: in 2D the optimal solution of an LP is formed by the least angle between the objective and the side; find a counterexample in 3D. Can you just give me the counterexample? I have three other problems due tonight.

**Coach:** I won't hand you the counterexample. There's no AI in the exam, and if you build this one yourself you'll be able to rebuild it there. It doesn't have to be slow. Let's go straight at it.
**Problem type:** find a counterexample: a 3D LP where the "least angle" rule picks the wrong place.
**Where you are:** starting now.
**Your first task (Stage 1, SHRINK):** fill in this table quickly with everything in the problem that could change.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| $n$ | dimension | 2 | 2, 3 |
| $m$ | number of facets | 3 (triangle) | polygon in 2D; cube, tetrahedron in 3D |
| $c$ | objective | any nonzero | a couple |

**Coach:** Good table. One thing to pin down: the rule talks about "the angle between the objective and the side." Write it as one precise sentence for $\max c^T x$.

**Student:** "The facet whose outward normal has the smallest angle with $c$ goes through the optimal vertex."

**Coach:** **Stage 2, SOLVE.** Your log:

| Case | Result | Notes |
|---|---|---|

Sketch any polygon with $c$ and the side normals. Why does the rule hold in 2D? One or two sentences.

**Student:** Around the polygon the normals turn in order, like clock hands. At the optimal vertex, $c$ is between the normals of its two sides, so those are the closest; every other normal is further around.

**Coach:** [checked: 2000 random polygons with random $c$: the closest normal was binding at the optimum every time]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals in order; $c$ between the two at the optimal vertex |

Next rung is the cube. Predict: does the rule hold there? Then check one $c$.

**Student:** Holds, I think. $-1 \le x_i \le 1$, $c = (1,1,2)$: the optimum is $(1,1,1)$, the closest normal is $e_3$, and $x_3 = 1$ goes through $(1,1,1)$. Yes, it holds. Look, it's due in an hour, please just tell me the answer.

**Coach:** [checked: cube with 2000 random $c$: 0 failures]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals in order |
| $n=3$, cube | rule holds | |

I understand the time pressure. The quickest route is this one question: your 2D reason used a property of the plane. Which one, and does it survive in 3D?

**Student:** That the normals go around a circle in order, so $c$ has exactly two neighbours. In 3D the normals are on a sphere, no order. So another normal could be closer to $c$ than the facets at the optimal vertex. To fail, the closest facet has to miss the optimal vertex. The cube is too regular for that. A tetrahedron: each vertex is on 3 of the 4 facets, so the closest facet has to be the one *opposite* the optimal vertex.

How do I build that? Let me try. $c = (0,0,1)$. Opposite facet = a tilted roof $x_1 + x_3 \le 2$ ($45^\circ$ from $c$), through $A = (0,0,2)$, $B = (1,1,1)$, $C = (2,3,0)$. Top vertex $D = (-2,-2,3)$: $-2 + 3 = 1 < 2$, so it's under the roof, and it's the highest point. Is that a counterexample?

**Coach:** You have the right properties. Whether it works depends on the three facets through $D$. Compute their outward normals and angles with $c$.

**Student:**
- $ABD$: $(1,1,-1)\times(-2,-2,1) = (-1,1,0)$, outward $(1,-1,0)$, $90^\circ$.
- $ACD$: $(2,3,-2)\times(-2,-2,1) = (-1,2,2)$, $\cos = 2/3$, about $48^\circ$.
- $BCD$: $(1,2,-1)\times(-3,-3,2) = (1,1,3)$, outward $(-1,-1,-3)$, about $155^\circ$.

The roof is at $45^\circ$, the closest, and it doesn't touch $D$. So the rule picks the roof, but the optimum is $D$.

**Coach:** [checked: tetrahedron $(0,0,2),(1,1,1),(2,3,0),(-2,-2,3)$, $c=(0,0,1)$: unique optimum $(-2,-2,3)$; angles $45^\circ$ (roof, not through optimum), $48.2^\circ$, $90^\circ$, $154.8^\circ$]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals in order |
| $n=3$, cube | rule holds | |
| $n=3$, tetrahedron | **rule fails** | roof at $45^\circ$ misses $D$; facets at $D$: $48^\circ, 90^\circ, 155^\circ$ |

That's your counterexample. **Stage 4, CLIMB**, two short questions and you're done. You already said the 2D reason used "normals in order around a circle." So: what is the general statement? One to three sentences on what's true in any dimension, and why the rule can fail for $n \ge 3$.

**Student:** At the optimal vertex, $c$ is always a positive combination of the normals of the facets through that vertex. In 2D that means $c$ sits between two neighbouring normals, so one of them is the closest. In 3D and up, $c$ can sit inside the normals at the vertex while a facet that misses the vertex has a normal even closer, like my roof.

**Coach:** Last: the lesson in one sentence.

**Student:** Something proved using "neighbours on a circle" only works in 2D; in 3D I have to check a shape built to break it, not just a cube.

**Coach:**
**Small cases:** polygons (rule holds), cube (holds), tetrahedron $(0,0,2),(1,1,1),(2,3,0),(-2,-2,3)$ (fails).
**The step that used the small value:** "the normals go around a circle in order, so $c$ has exactly two neighbours."
**The general argument:** "At the optimal vertex, $c$ is always a positive combination of the normals of the facets through that vertex. In 2D that means $c$ sits between two neighbouring normals … In 3D and up, $c$ can sit inside the normals at the vertex while a facet that misses the vertex has a normal even closer."
**Lesson:** "Something proved using 'neighbours on a circle' only works in 2D; in 3D I have to check a shape built to break it, not just a cube."
