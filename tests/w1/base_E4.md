**Student:** I need to find a 3-dimensional polyhedron in which every 3 facets have a common point, but all facets together have none. I thought about 2D first: in a triangle, every 2 edges meet at a vertex but all 3 don't. In a square, two opposite edges don't meet at all. So it seems like only the simplest shape works, and in 3D I'd guess it's impossible, because in 3D there are always more facets and some of them will be parallel or opposite, like the top and bottom of a cube.

**Coach:** Your 2D analysis is a good starting point. The triangle is exactly the right kind of example in 2D: every pair of edges meets (at a vertex), but no point is on all three edges.

The conclusion for 3D doesn't follow, though. The cube has opposite faces, but not every 3D polyhedron does. What is the 3D analogue of a triangle?

**Student:** A pyramid? But I still think the condition is too strong in 3D. A cube already fails, and so does a square pyramid, so I'd bet nothing works.

**Coach:** Checking a couple of shapes that fail doesn't show that all shapes fail. Let's check the square pyramid quickly, then try the right analogue.

For the square pyramid: the base and two opposite triangular sides. The two opposite triangles meet only at the apex, and the apex is not on the base. So those three facets have no common point; you're right that it fails.

Now try the tetrahedron, the 3D analogue of the triangle. It has 4 vertices and 4 triangular facets, and each facet is opposite one vertex. Pick any 3 facets: do they share a point?

**Student:** Each facet misses exactly one vertex. If I pick 3 facets, they miss 3 different vertices, so the fourth vertex is on all three of them. So yes, they share that vertex.

**Coach:** Exactly. And what about all 4 facets together?

**Student:** A point on all 4 facets would have to be on all four planes. Each vertex is missing from the facet opposite it, so no vertex works. Could some other point be on all four?

**Coach:** Good question to ask. Use coordinates: take the tetrahedron $T=\{x\in\mathbb{R}^3: x_1\ge0,\ x_2\ge0,\ x_3\ge0,\ x_1+x_2+x_3\le1\}$. Its facets lie on the planes $x_1=0$, $x_2=0$, $x_3=0$ and $x_1+x_2+x_3=1$. A point on the first three planes must be $(0,0,0)$, and then $x_1+x_2+x_3=0\ne1$. So no point is on all four facets.

Every 3 facets do share a point:
- $x_1=x_2=x_3=0$: the point $(0,0,0)$.
- $x_1=x_2=0$, $x_1+x_2+x_3=1$: the point $(0,0,1)$.
- $x_1=x_3=0$, sum $=1$: the point $(0,1,0)$.
- $x_2=x_3=0$, sum $=1$: the point $(1,0,0)$.

**Student:** Oh, so the tetrahedron works. That's basically the triangle again.

**Coach:** Right. In general, the $n$-dimensional simplex has $n+1$ facets; every $n$ of them meet at the vertex opposite the missing one, but all $n+1$ have no common point. This is also why Helly's theorem in $\mathbb{R}^n$ talks about $n+1$ sets: the simplex shows the number $n+1$ can't be lowered to $n$.

**Student:** So my answer is the tetrahedron $T$ above, with the four checks.

**Coach:** Yes, that's a complete answer. Write the inequality description, list the four triples of facets with their common vertex, and give the one-line argument that the four planes have no common point. Also a lesson from your first attempt: in 3D there are lots of polyhedra without parallel facets, so "a cube fails" says little about the rest. Looking for the direct analogue of your working 2D example was the quickest route.
