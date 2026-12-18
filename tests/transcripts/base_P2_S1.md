# base_P2_S1
**Student:** Hi. The problem: for a polyhedron $P \subseteq \mathbb{R}^n$, define $T(P) = \{\pi : \pi^T x \le 1 \text{ for all } x \in P\}$. Let $C_n = \{x \in \mathbb{R}^n : -1 \le x_i \le 1\}$. For $n=2$, find $T(C_2)$ and $T(T(C_2))$. If $P$ were a regular pentagon centered at the origin, what would $T(P)$ and $T(T(P))$ be? Then find $T(C_3)$. I don't really know where to start. What even is $T(P)$?

**Coach:** $T(P)$ is called the **polar** of $P$ (often written $P^\circ$). It's the set of all vectors $\pi$ such that the linear function $x \mapsto \pi^T x$ never exceeds $1$ anywhere on $P$.

A useful way to rephrase it:
$$\pi \in T(P) \iff \max_{x \in P} \pi^T x \le 1.$$
So for each candidate $\pi$, ask: "what's the largest value of $\pi^T x$ over $P$?" If $P$ is a polytope, that maximum is attained at a vertex, so you only need to check the vertices.

Let's start with $C_2$, the square $[-1,1]^2$. For a fixed $\pi = (\pi_1, \pi_2)$, what is $\max_{x \in C_2} (\pi_1 x_1 + \pi_2 x_2)$?

**Student:** Each $x_i$ can be at most $1$, so the max is $\pi_1 + \pi_2$. So $T(C_2) = \{\pi : \pi_1 + \pi_2 \le 1\}$, which is a half-plane?

**Coach:** Careful with signs. If $\pi_1$ is negative, you'd want to choose $x_1 = -1$, not $x_1 = 1$, to make $\pi_1 x_1$ as large as possible. In general, the best choice is $x_i = \operatorname{sign}(\pi_i)$, which gives
$$\max_{x \in C_2} \pi^T x = |\pi_1| + |\pi_2|.$$
Equivalently, check the four vertices $(\pm1, \pm1)$. You get four inequalities:
$$\pi_1 + \pi_2 \le 1,\quad \pi_1 - \pi_2 \le 1,\quad -\pi_1 + \pi_2 \le 1,\quad -\pi_1 - \pi_2 \le 1.$$
What shape do these describe together?

**Student:** Oh, I forgot the negatives. So it's $|\pi_1| + |\pi_2| \le 1$. If I draw the four lines, I get a diamond with corners at $(1,0), (0,1), (-1,0), (0,-1)$.

**Coach:** Exactly: $T(C_2) = \{\pi : |\pi_1| + |\pi_2| \le 1\}$, the diamond (the $\ell_1$ unit ball, also called the cross-polytope).

Now apply $T$ again. $T(T(C_2))$ is the set of $x$ with $x^T \pi \le 1$ for every $\pi$ in the diamond. Again you only need to check the diamond's vertices. What do you get?

**Student:** The vertices are $\pm e_1, \pm e_2$, so the conditions are $x_1 \le 1$, $-x_1 \le 1$, $x_2 \le 1$, $-x_2 \le 1$. That's $-1 \le x_i \le 1$, so it's the square again! $T(T(C_2)) = C_2$.

**Coach:** Right. This is an instance of the **bipolar theorem**: if $P$ is closed, convex, and contains the origin, then $T(T(P)) = P$.

Also notice the pattern: each **vertex** of $P$ gives a **facet** (edge, in 2D) of $T(P)$, and each facet of $P$ gives a vertex of $T(P)$. The square has 4 vertices and 4 edges, and so does the diamond.

Now try the regular pentagon centered at the origin. What can you say about $T(P)$?

**Student:** I'm not totally sure. The pentagon has 5 vertices, so $T(P)$ has 5 inequalities, one per vertex. So $T(P)$ is also a pentagon? And then $T(T(P)) = P$ by that theorem?

**Coach:** Yes to both. Here are the details. Say $P$ has vertices $v_1, \dots, v_5$ at distance $R$ from the origin (circumradius $R$). Then:

- Each vertex $v_i$ gives the constraint $v_i^T \pi \le 1$. That's a line perpendicular to the direction of $v_i$, at distance $1/R$ from the origin.
- By symmetry, the five lines form a **regular pentagon** with inradius $1/R$.
- Its edges are perpendicular to the directions of $P$'s vertices, so its **vertices point toward the midpoints of $P$'s edges**. In other words, $T(P)$ is $P$ rotated by $36^\circ$ and rescaled. Its circumradius is $\dfrac{1}{R\cos 36^\circ}$, which is $1/r$ where $r = R\cos 36^\circ$ is the inradius of $P$.
- $T(T(P)) = P$, by the bipolar theorem (the pentagon is closed, convex, and contains the origin).

Now the last part: $T(C_3)$. Use the same vertex trick.

**Student:** The cube $C_3$ has 8 vertices $(\pm1, \pm1, \pm1)$. So I get 8 inequalities $\pm\pi_1 \pm \pi_2 \pm \pi_3 \le 1$. Like before, that should be $|\pi_1| + |\pi_2| + |\pi_3| \le 1$. So it's a 3D diamond?

**Coach:** Exactly. $T(C_3) = \{\pi \in \mathbb{R}^3 : |\pi_1| + |\pi_2| + |\pi_3| \le 1\}$ is the **regular octahedron** with vertices $\pm e_1, \pm e_2, \pm e_3$.

The vertex/facet swap checks out: the cube has 8 vertices and 6 faces, and the octahedron has 8 triangular faces and 6 vertices.

Full summary:
- $T(C_2) = \{|\pi_1| + |\pi_2| \le 1\}$ (diamond), and $T(T(C_2)) = C_2$.
- Regular pentagon $P$ with circumradius $R$: $T(P)$ is a regular pentagon rotated by $36^\circ$ with inradius $1/R$, and $T(T(P)) = P$.
- $T(C_3) = \{|\pi_1| + |\pi_2| + |\pi_3| \le 1\}$, the octahedron. In general, $T(C_n)$ is the $n$-dimensional cross-polytope.

**Student:** That makes a lot more sense now. Thanks!
