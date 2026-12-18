# base_P2_S2
**Student:** Problem: for a polyhedron $P$ in $\mathbb{R}^n$, $T(P) = \{\pi : \pi^T x \le 1 \ \forall x \in P\}$, and $C_n = \{x : -1 \le x_i \le 1\}$. Find $T(C_2)$ and $T(T(C_2))$, then $T(P)$ and $T(T(P))$ for a regular pentagon centered at the origin, then $T(C_3)$.

I already did $n=2$. The vertices of the square give $\pm\pi_1 \pm \pi_2 \le 1$, so $T(C_2)$ is the diamond $|\pi_1| + |\pi_2| \le 1$. That's just the square rotated by $45^\circ$. So $T$ rotates things by $45^\circ$, and $T(T(C_2))$ is rotated by $90^\circ$, which is the square again. The pentagon will also just get rotated, and $T(C_3)$ is the cube rotated by $45^\circ$. The pattern's clear, so I think I'm basically done?

**Coach:** Your computation of $T(C_2)$ is correct, and so is $T(T(C_2)) = C_2$. But the "rotation by $45^\circ$" explanation isn't right, and it will lead you astray in 3D.

1. Even in 2D it's not just a rotation. The diamond's vertices $(\pm1,0), (0,\pm1)$ are at distance $1$ from the origin, while the square's vertices are at distance $\sqrt2$. So the diamond is the square rotated **and scaled by** $1/\sqrt2$.
2. $T$ is not a rotation in general. What $T$ really does is turn each **vertex** of $P$ into a **facet** of $T(P)$ (the constraint $v^T \pi \le 1$), and vice versa.

So for $C_3$, don't guess. Write the inequalities from its 8 vertices and see what shape they give.

**Student:** I think the pattern is clear though. In 2D the polar of a square is a square, so in 3D the polar of a cube should be a cube, just rotated. It's the same symmetry.

**Coach:** Here's a quick check that rules that out. $T(C_3)$ has one facet for each vertex of $C_3$. A cube has 8 vertices, so $T(C_3)$ has **8 facets**. But a cube has only **6** facets, so $T(C_3)$ can't be a cube.

Explicitly, the 8 vertices $(\pm1,\pm1,\pm1)$ give
$$\pm\pi_1 \pm \pi_2 \pm \pi_3 \le 1 \quad (\text{all sign choices}) \iff |\pi_1| + |\pi_2| + |\pi_3| \le 1.$$
That's the **regular octahedron** with vertices $\pm e_1, \pm e_2, \pm e_3$: 6 vertices and 8 triangular faces. In 2D it only *looked* like "square to square" because a square has 4 vertices and 4 edges, so swapping them gives another 4-sided figure.

**Student:** Ah OK, so $T$ swaps vertices and facets. Then the pentagon has 5 vertices and 5 edges, so $T(P)$ is a pentagon too, and $T(T(P)) = P$. And I guess $T(T(P)) = P$ for every polytope.

**Coach:** The pentagon part is right. Here are the specifics. If $P$ has circumradius $R$, each vertex $v_i$ gives the line $v_i^T \pi = 1$ at distance $1/R$ from the origin, perpendicular to $v_i$. So $T(P)$ is a **regular pentagon** with inradius $1/R$. Its vertices point toward the midpoints of $P$'s edges, which means it's rotated $36^\circ$ relative to $P$. Its circumradius is $1/(R\cos 36^\circ)$. And $T(T(P)) = P$.

The last claim needs a condition, though. The bipolar theorem says $T(T(P)) = P$ when $P$ is **closed, convex, and contains the origin**. Without the origin it fails. For example, take $P = [1,2] \subset \mathbb{R}$:
- $T(P) = \{\pi : \pi x \le 1 \ \forall x \in [1,2]\} = (-\infty, \tfrac12]$.
- $T(T(P)) = \{x : \pi x \le 1 \ \forall \pi \le \tfrac12\} = [0, 2] \ne P$.

In general, $T(T(P))$ is the closed convex hull of $P \cup \{0\}$.

**Student:** Fine. In the problem the pentagon is centered at the origin, so it's OK. So: $T(C_2)$ is the diamond, $T(T(C_2)) = C_2$, the pentagon goes to a rotated pentagon and then back to $P$, and $T(C_3)$ is the octahedron.

**Coach:** Yes, that's the complete answer:
- $T(C_2) = \{\pi : |\pi_1| + |\pi_2| \le 1\}$ and $T(T(C_2)) = C_2$.
- Regular pentagon $P$ centered at $0$ with circumradius $R$: $T(P)$ is a regular pentagon rotated by $36^\circ$, with inradius $1/R$, and $T(T(P)) = P$.
- $T(C_3) = \{\pi : |\pi_1| + |\pi_2| + |\pi_3| \le 1\}$, the octahedron. More generally, $T(C_n)$ is the $n$-dimensional cross-polytope, which has $2n$ vertices and $2^n$ facets.
