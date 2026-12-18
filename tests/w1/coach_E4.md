**Student:** Ch. 8 #15: find a 3D polyhedron where every 3 facets have a common point, but all facets together have none. I'd take a cube: three facets meet at a corner, and all six obviously don't share a point.

**Coach:** **Problem type:** construct an example. **Where you are:** you have a candidate, the cube. Before testing it, Stage 1, SHRINK: list everything that could be a different number, size or shape here:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Dimension $n$: it's 3 in the problem, so 3. Shape: cube, maybe a box.

**Coach:** Read the statement again: which quantities are written as numbers that could be changed without changing the kind of question?

**Student:** The "3" in "every 3 facets", and the dimension 3. And the number of facets the polyhedron has. So: $n$ (could do 1, 2, 3), how many at a time (I guess $n$), number of facets, and shape.

**Coach:** Good, logged. Your shape row lists only cube and box. Is there anything always true of boxes that might matter here?

**Student:** Boxes have opposite parallel facets. Fine, I'll add "other shapes" but I'm confident in the cube.

**Coach:** Then test it, Stage 2. Pick any 3 facets of the cube, not just three around a corner. Do they always share a point?

**Student:** Top, bottom and front: top and bottom are parallel and never meet. So no. Cube fails. OK, a box will fail the same way.

**Coach:** Logged.

| Case | Result | Notes |
|---|---|---|
| cube | fails | opposite facets disjoint |

Now the smaller rungs of your $n$ row. In $\mathbb{R}^2$ the question reads: a polygon where every 2 edges meet but all edges don't. What's the fewest number of edges that could work?

**Student:** With 2 edges or fewer it's not even bounded... and "all" would equal "every 2". So at least 3. A triangle: every two edges meet at a vertex, all three don't. That works. And a square fails (opposite sides). So I'd say: in any dimension, take a polygon-like shape with few sides, and in 3D a triangular prism should do it, it's the 3D triangle.

**Coach:** That's a general claim from the 2D case. Before trusting it, predict and check: in the triangular prism, do every 3 facets meet?

**Student:** Prediction: yes. Facets are top, bottom, and three rectangles. Hmm, top, bottom, and any rectangle: top and bottom are parallel. Fails. So the prism isn't the right "3D triangle".

**Coach:** Checked: the prism fails because top and bottom are disjoint.

| Case | Result | Notes |
|---|---|---|
| $n=2$ triangle | works | 3 edges |
| $n=2$ square | fails | opposite sides |
| prism | fails | prediction wrong; parallel top/bottom |

Look back at your triangle: what is the fewest number of facets that could work in 3D, and where does each triple of facets have to meet?

**Student:** In 2D I needed 3 edges, one more than 2. So in 3D the fewest would be 4 facets, and each 3 of them should meet at a vertex. That's a tetrahedron: each vertex lies on exactly 3 of the 4 facets, and the 4th facet is opposite. E.g. $x\ge0$, $x_1+x_2+x_3\le1$.

**Coach:** Before I log it, predict: do all 4 facets share a point?

**Student:** No: a point on all four would have $x_1=x_2=x_3=0$ and $x_1+x_2+x_3=1$, impossible. And any 3 facets: drop one, you get a vertex, like dropping $x_3\ge0$ gives $(0,0,1)$.

**Coach:** Checked: every one of the 4 triples meets at a vertex, and all 4 have no common point. Also do the $n=1$ rung for completeness: a segment.

**Student:** Segment $[0,1]$: facets $\{0\}$ and $\{1\}$. Every 1 facet is nonempty, both together are empty. Works.

**Coach:** Stage 4, CLIMB. Which step of your 2D argument used the specific value $n=2$, and why did your first 3D guess go wrong?

**Student:** In 2D "two lines meet in a point unless parallel", so avoiding parallel edges was enough. In 3D three planes can fail to meet even without all being parallel, if two are parallel. The prism copied the triangle's shape but added parallel facets. What I actually needed was $n+1$ facets, each $n$ meeting at a vertex.

**Coach:** State the general answer in one to three sentences.

**Student:** The tetrahedron $x\ge0$, $x_1+x_2+x_3\le1$ works: any 3 of its 4 facets meet at a vertex, but all 4 don't. Generally the $n$-simplex has $n+1$ facets, every $n$ of which meet, but all don't, so Helly's theorem in $\mathbb{R}^n$ really needs $n+1$, not $n$.

**Coach:** Agrees with every log row, segment, triangle and tetrahedron. Your one-sentence lesson?

**Student:** Lesson: don't copy a 2D example into 3D by extruding it, and don't trust the cube; count how many facets you need first.

**Coach:** **Small cases:** cube and prism fail; segment, triangle, tetrahedron work.
**The step that used the small value:** "In 2D 'two lines meet in a point unless parallel', so avoiding parallel edges was enough… What I actually needed was $n+1$ facets, each $n$ meeting at a vertex."
**The general argument:** "The tetrahedron $x\ge0$, $x_1+x_2+x_3\le1$ works: any 3 of its 4 facets meet at a vertex, but all 4 don't. Generally the $n$-simplex has $n+1$ facets, every $n$ of which meet, but all don't, so Helly's theorem in $\mathbb{R}^n$ really needs $n+1$."
**Lesson:** "Don't copy a 2D example into 3D by extruding it, and don't trust the cube; count how many facets you need first."
