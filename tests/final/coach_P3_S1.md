**Student:** Ch. 2 #32 says: in 2D you can characterize the optimal solution of an LP as being formed by the least angle between the objective and the side. Find a counterexample to this idea in 3D. I honestly don't know where to start.

**Coach:** **Problem type:** find a counterexample. In plain words: there is a rule that picks the optimal corner in 2D, and you must build a 3D LP where that rule picks wrong.
**Where you are:** at the start, which is fine.
**Your first task (Stage 1, SHRINK):** list everything in this problem that could be a different number, size or shape, one per row.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| $n$ | dimension | 2 | 2, 3 |
| $c$ | objective direction | any nonzero vector | a few directions |

That's all I can think of.

**Coach:** Good start, and you already have both 2 and 3 in your dimension row. Now look at the feasible region itself. Is there anything about the shape you could make smaller or bigger?

**Student:** The number of sides. In 2D a triangle has 3, a square 4, a hexagon 6. In 3D I'd use a cube, 6 faces. So a row: $m$ = number of facets, values 3, 4, 6 in 2D and 6 in 3D.

**Coach:** Logged; it's your ladder. One more thing before we solve: the rule in the book is said loosely. "The angle between the objective and the side": the angle between $c$ and what, exactly? Write the rule as one precise sentence for $\max c^T x$.

**Student:** I guess the angle between $c$ and the outward normal of the side. So: "the side whose outward normal makes the smallest angle with $c$ goes through the optimal vertex."

**Coach:** That is a precise, testable rule. **Stage 2, SOLVE.** Here is your log:

| Case | Result | Notes |
|---|---|---|

Sketch a hexagon, draw $c$, and draw the outward normal of each side. Does the rule pick a side through the optimal vertex? And more important: *why*?

**Student:** It works. The optimal vertex has two sides, and their normals are on either side of $c$. If I walk around the hexagon, the normals turn around in order, like the hours on a clock. So $c$ sits between two neighbouring normals, and every other normal is further around the circle, so it makes a bigger angle.

**Coach:** [checked: 2000 random polygons with random $c$: the closest normal was binding at the optimum every time]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals go around a circle in order; $c$ sits between the two normals at the optimal vertex |

**Stage 3, SPOT.** Next rung in your table is the cube. Before you work it out: do you expect the rule to hold there?

**Student:** I think yes. Cube $-1 \le x_i \le 1$, $c = (1,2,3)$. The optimum is $(1,1,1)$, on the facets $x_1 = 1$, $x_2 = 1$, $x_3 = 1$. The closest normal is $e_3$, because 3 is the biggest entry of $c$, and $x_3 = 1$ goes through $(1,1,1)$. It holds, and I think for any $c$ on the cube, since the closest normal is always the axis of the biggest entry of $c$, with the matching sign.

**Coach:** [checked: cube with 2000 random $c$: 0 failures]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals in order around a circle |
| $n=3$, cube | rule holds | closest normal = axis of the largest $\lvert c_i \rvert$, always binding |

Your prediction was right. Now go back to your 2D reason. What property of 2D did it use? Is that still true in 3D?

**Student:** It used that the normals go around in a circle, in order, so "between" means between two neighbours. In 3D the normals point anywhere on a sphere. There's no "next one around". So I guess $c$ is surrounded by the three normals at the optimal vertex, but some other normal might still be closer? I don't see how to make that happen though.

**Coach:** That's a real step. Let's turn it into a target. For a shape to break your precise rule, what must be true about the closest facet and the optimal vertex?

**Student:** The closest facet must *not* go through the optimal vertex. But the cube can't do that: whatever the corner, the closest normal is one of its three facets. I don't know what to change about the shape.

**Coach:** Look at your $m$ row. What is the 3D polytope with the fewest facets?

**Student:** A tetrahedron, 4 facets. Oh, and at each vertex 3 of the 4 facets meet, so only one facet misses the optimal vertex: the one opposite it. So I need that opposite facet to be the closest one to $c$.

Let me try $c = (0,0,1)$. I want a tilted "roof" facet that misses the top vertex. Roof through $A = (1,0,0)$, $B = (1,1,0)$, $C = (0,1,1)$, and top vertex $D = (-1,1,\tfrac32)$. Roof normal: $(B-A)\times(C-A) = (0,1,0)\times(-1,1,1) = (1,0,-1)$. That points down, so the angle with $c$ is $135^\circ$. Hmm, so the roof is not close to $c$ at all?

**Coach:** Check the third component of that cross product.

**Student:** Third component is $0\cdot 1 - 1\cdot(-1) = 1$, not $-1$. So the normal is $(1,0,1)$, the roof is $x_1 + x_3 \le 1$, angle $45^\circ$. $D$ gives $-1 + \tfrac32 = \tfrac12 < 1$, so $D$ is under the roof and not on it. Good.

Now the three facets through $D$. Facet $ACD$: $(C-A)\times(D-A) = (-1,1,1)\times(-2,1,\tfrac32) = (\tfrac12,-\tfrac12,1)$, so the normal is $(1,-1,2)$. Its angle with $c$: $\cos = 2/\sqrt6 \approx 0.816$, about $35^\circ$. That's *closer* than the roof. So this one fails: the closest facet goes through $D$.

**Coach:** Use the failure as data. Your roof did its job. Which property did the facets through $D$ lack?

**Student:** They all have to be steeper than the roof, more than $45^\circ$ from $c$. $ACD$ came out too flat. I think it's because $D$ sits straight "behind" $C$ in the $x_2$ direction, so the facet from $C$ up to $D$ is gentle. Let me move $D$ sideways: $D = (-1,2,\tfrac32)$. Still under the roof: $-1 + \tfrac32 = \tfrac12 < 1$.

- $ACD$: $(-1,1,1)\times(-2,2,\tfrac32) = (-\tfrac12,-\tfrac12,0)$, normal $(-1,-1,0)$, angle $90^\circ$.
- $BCD$: normal $(2,1,2)$, $\cos = 2/3$, about $48^\circ$.
- $ABD$: normal $(-3,0,-4)$, $\cos = -4/5$, about $143^\circ$.
- Roof $ABC$: $(1,0,1)$, $45^\circ$.

The top vertex is $D$ with $x_3 = \tfrac32$, and the closest facet is the roof, which doesn't touch $D$. Counterexample?

**Coach:** [checked: tetrahedron $A,B,C,D=(-1,2,\tfrac32)$, $c=(0,0,1)$: unique optimum $D$; angles $45^\circ$ (roof, not through $D$), $48.2^\circ$, $90^\circ$, $143.1^\circ$]

| Case | Result | Notes |
|---|---|---|
| $n=2$, polygons | rule holds | normals in order around a circle |
| $n=3$, cube | rule holds | too regular |
| $n=3$, tetrahedron, $D=(-1,1,\tfrac32)$ | rule holds | facet $ACD$ at $35^\circ$, too flat |
| $n=3$, tetrahedron, $D=(-1,2,\tfrac32)$ | **rule fails** | roof at $45^\circ$ misses $D$; facets at $D$: $48^\circ, 90^\circ, 143^\circ$ |

Yes, that's a counterexample. **Stage 4, CLIMB.** Which step of your 2D argument used the fact that $n = 2$?

**Student:** The step where I said "every other normal is further around the circle, so it makes a bigger angle." That only works because in 2D the normals sit on a circle in order, and $c$ is squeezed between two neighbours. In 3D the normals at the optimal vertex surround $c$ on a sphere like a triangle, and another normal can sit just outside that triangle but still be closer to $c$ than all three corners.

**Coach:** So what is the general statement? In one to three sentences: what is true for every $n$, and why does the least-angle rule stop working once $n \ge 3$?

**Student:** At the optimal vertex, $c$ always lies "inside" the normals of the facets through that vertex (it's a positive combination of them). In 2D, being inside means being between two neighbours on a circle, and that forces the closest normal to be one of them. For $n \ge 3$, being inside a spread-out set of normals doesn't make one of them the closest, so a facet that misses the optimal vertex can be closest to $c$, like the roof of my tetrahedron.

**Coach:** Last step: write the lesson in one sentence.

**Student:** A 2D rule that depends on directions going around a circle in order can break in 3D, where directions live on a sphere and have no order.

**Coach:**
**Small cases:** polygons (rule holds), cube (holds), tetrahedron with $D=(-1,1,\tfrac32)$ (holds), tetrahedron with $D=(-1,2,\tfrac32)$ (fails).
**The step that used the small value:** "every other normal is further around the circle, so it makes a bigger angle."
**The general argument:** "At the optimal vertex, $c$ always lies inside the normals of the facets through that vertex … for $n \ge 3$, being inside a spread-out set of normals doesn't make one of them the closest, so a facet that misses the optimal vertex can be closest to $c$."
**Lesson:** "A 2D rule that depends on directions going around a circle in order can break in 3D, where directions live on a sphere and have no order."
