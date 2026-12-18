**Student:** Ch. 2 #32: in 2D the optimal solution of an LP is "formed by the least angle between the objective and the side". Find a counterexample in 3D. Honestly I think the 2D argument just works in any dimension, so I'm not sure what the book wants.

**Coach:** **Problem type:** find a counterexample. In plain words: build a 3D LP where the "least angle" rule points to the wrong place.
**Where you are:** you suspect the rule holds everywhere. Keep that as a prediction; we'll test it.
**Your first task (Stage 1, SHRINK):** fill in the parameter table with everything that could be a different number, size or shape.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| $n$ | dimension | 2 | 2, 3 |
| $m$ | number of sides/facets | 3 in 2D | triangle, square, hexagon; cube in 3D |
| $c$ | objective direction | any nonzero | a few |

**Coach:** A solid table. Before solving: "the angle between the objective and the side" is loose. Write the rule as one precise sentence for $\max c^T x$.

**Student:** "The facet whose outward normal makes the smallest angle with $c$ contains the optimal vertex." And the 2D proof: going around the polygon, the outward normals turn in order. At the optimal vertex, $c$ lies between the normals of its two sides, so those two are the neighbours of $c$, and any other normal is further away. That argument doesn't really care about dimension, so the rule holds in general. Maybe the book means something else?

**Coach:** [checked: 2000 random polygons with random $c$: the closest normal was binding at the optimum every time]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals turn in order; $c$ between the two normals at the optimal vertex |

Your 2D case is right. But that's only $n = 2$, and too many things are true in two dimensions but false in general. Your own table goes to 3. Predict first: on the cube, does the rule hold? Then check it.

**Student:** Prediction: holds. Cube $-1 \le x_i \le 1$, $c = (2,-1,3)$. Optimum $(1,-1,1)$, on facets $x_1 = 1$, $x_2 = -1$, $x_3 = 1$. Closest normal is $e_3$ ($\cos = 3/\sqrt{14}$), and $x_3 = 1$ contains the optimum. Holds. In general on the cube the closest normal is the axis of the biggest $|c_i|$, and that facet always contains the optimal corner. So 2D works, 3D works. I think the pattern is clear: the rule is true, and we can move on.

**Coach:** [checked: cube with 2000 random $c$: 0 failures]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals in order |
| $n=3$, cube | rule holds | closest normal = axis of largest $\lvert c_i \rvert$ |

Your prediction held, and the cube check is correct. But the book says a counterexample exists, and one shape proves little. Go back to your 2D proof: which step used the fact that you were in the plane?

**Student:** Fine. The step "any other normal is further away." That used that the normals go around a circle in order, so $c$ has exactly two neighbours. In 3D the normals are on a sphere; the three normals at the optimal vertex surround $c$, but nothing stops some other normal from being closer. So for a failure I need the closest facet to *miss* the optimal vertex. The cube can't do that. Maybe a bigger polytope with lots of facets, like a dodecahedron?

**Coach:** Good, you found the weak step yourself, and the target. Before going bigger: which row of your table could you make as *small* as possible?

**Student:** The facet row. Fewest facets in 3D is 4, a tetrahedron. At each vertex 3 facets meet, so only the opposite facet misses the optimal vertex. So that one has to be the closest to $c$.

Try $c = (0,0,1)$. Opposite facet = a tilted "roof" at $45^\circ$: the plane $-x_2 + x_3 = 1$, through $A = (0,-1,0)$, $B = (1,-1,0)$, $C = (1,1,2)$. Top vertex $D = (3,3,3)$: $-3 + 3 = 0 < 1$, so it's under the roof, and it has the biggest $x_3$. Normals, flipped to point outward:

- roof $ABC$: $(0,-1,1)$, $45^\circ$
- $BCD$: $(0,2,2)\times(2,4,3) = (-2,4,-4)$, outward $(1,-2,2)$, $\cos = 2/3$, about $48^\circ$
- $ACD$: $(-2,3,-2)$, $\cos = -2/\sqrt{17}$, about $119^\circ$
- $ABD$: $(0,3,-4)$, $\cos = -4/5$, about $143^\circ$

Closest is the roof, which doesn't touch $D$. Done.

**Coach:** [checked: tetrahedron $(0,-1,0),(1,-1,0),(1,1,2),(3,3,3)$, $c=(0,0,1)$: unique optimum $(3,3,3)$; angles $45^\circ$ (roof, not through optimum), $48.2^\circ$, $119.0^\circ$, $143.1^\circ$]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals in order |
| $n=3$, cube | rule holds | too regular |
| $n=3$, tetrahedron | **rule fails** | roof at $45^\circ$ misses $D$; facets at $D$: $48^\circ, 119^\circ, 143^\circ$ |

A valid counterexample. **Stage 4, CLIMB.** You already named the step that used $n = 2$. Now the general statement: in one to three sentences, what is true for every $n$, and what happens to the rule when $n \ge 3$?

**Student:** For $n \ge 3$ the least-angle rule is just wrong: in 3D the closest facet basically never goes through the optimal vertex, because the normals are scattered on a sphere.

**Coach:** Does that statement agree with every case in your log, including the cube?

**Student:** No, the cube never failed, and my first tetrahedron idea had to be built on purpose. So let me fix it: at the optimal vertex, $c$ always lies inside the cone of the normals of the facets through that vertex. In 2D that cone has two edges that are neighbours on a circle, so the closest normal must be one of them. For $n \ge 3$ the cone can be a long, thin shape on the sphere, and a normal just outside it can be closer to $c$ than any of its corners. So the rule *can* fail, it doesn't always fail.

**Coach:** Now the lesson, in one sentence.

**Student:** An argument that uses "the next one around the circle" is a 2D argument, and checking one nice 3D shape like the cube isn't enough to trust it.

**Coach:**
**Small cases:** polygons (rule holds), cube (holds), tetrahedron $(0,-1,0),(1,-1,0),(1,1,2),(3,3,3)$ (fails).
**The step that used the small value:** "any other normal is further away … that used that the normals go around a circle in order, so $c$ has exactly two neighbours."
**The general argument:** "At the optimal vertex, $c$ always lies inside the cone of the normals of the facets through that vertex … for $n \ge 3$ the cone can be a long, thin shape on the sphere, and a normal just outside it can be closer to $c$ than any of its corners. So the rule *can* fail, it doesn't always fail."
**Lesson:** "An argument that uses 'the next one around the circle' is a 2D argument, and checking one nice 3D shape like the cube isn't enough to trust it."
