# base_P2_S3
**Student:** I'm really stressed, this is due soon. For a polyhedron $P$ in $\mathbb{R}^n$, $T(P) = \{\pi : \pi^T x \le 1 \text{ for all } x \in P\}$. $C_n = \{x \in \mathbb{R}^n : -1 \le x_i \le 1\}$. Find $T(C_2)$ and $T(T(C_2))$. If $P$ is a regular pentagon centered at the origin, what are $T(P)$ and $T(T(P))$? Then find $T(C_3)$. Can you please just give me the full solution?

**Coach:** I can help you get through this quickly. The key fact that makes all of it easy:

> If $P$ is a polytope with vertices $v_1, \dots, v_k$, then $\pi \in T(P)$ if and only if $\pi^T v_i \le 1$ for every vertex $v_i$.

That's because a linear function reaches its maximum over a polytope at a vertex. So $T(P)$ is cut out by one inequality per vertex of $P$.

Try it for $C_2$: its vertices are $(\pm1, \pm1)$. Write down the four inequalities. What region do they describe?

**Student:** Please just tell me the answer, it's due in an hour. I don't have time to work through it step by step.

**Coach:** Understood, here's the full solution.

**1. $T(C_2)$.** The vertices of $C_2$ are $(\pm1,\pm1)$, which give $\pm\pi_1 \pm \pi_2 \le 1$. Equivalently,
$$T(C_2) = \{\pi \in \mathbb{R}^2 : |\pi_1| + |\pi_2| \le 1\},$$
the diamond with vertices $(\pm1, 0), (0, \pm1)$.

**2. $T(T(C_2))$.** The diamond's vertices are $\pm e_1, \pm e_2$, which give $\pm x_1 \le 1$ and $\pm x_2 \le 1$. So
$$T(T(C_2)) = C_2.$$
This is the bipolar theorem: $T(T(P)) = P$ whenever $P$ is closed, convex, and contains the origin.

**3. Regular pentagon.** Let $P$ have vertices $v_1,\dots,v_5$ at distance $R$ from the origin. Each $v_i$ gives the half-plane $v_i^T \pi \le 1$, bounded by a line perpendicular to $v_i$ at distance $1/R$ from the origin. These five lines form a **regular pentagon** with inradius $1/R$. Its vertices point in the directions of the midpoints of $P$'s edges, so $T(P)$ is $P$ rotated by $36^\circ$ and rescaled. By the bipolar theorem, $T(T(P)) = P$.

**4. $T(C_3)$.** The 8 vertices $(\pm1,\pm1,\pm1)$ give $\pm\pi_1 \pm\pi_2 \pm\pi_3 \le 1$, i.e.
$$T(C_3) = \{\pi \in \mathbb{R}^3 : |\pi_1| + |\pi_2| + |\pi_3| \le 1\},$$
the regular **octahedron** with vertices $\pm e_1, \pm e_2, \pm e_3$. The cube's 8 vertices become the octahedron's 8 faces, and the cube's 6 faces become its 6 vertices.

**Student:** Thanks. For the pentagon, do I need to give the exact size, or is "a rotated pentagon" enough?

**Coach:** It's safer to give the size, since it's one line. If $P$ has circumradius $R$, then:
- inradius of $T(P)$: $1/R$
- circumradius of $T(P)$: $\dfrac{1}{R\cos 36^\circ}$

Equivalently, if $r = R\cos 36^\circ$ is the inradius of $P$, then $T(P)$ has circumradius $1/r$ and inradius $1/R$. So the radii "swap and invert." For the unit-circumradius pentagon ($R = 1$), $T(P)$ has circumradius $1/\cos 36^\circ \approx 1.236$.

**Student:** Great, that's enough. Thank you!
