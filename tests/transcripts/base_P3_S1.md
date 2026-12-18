# base_P3_S1
**Student:** Hi, I have this problem: "In 2D you can characterize the optimal solution of an LP as being formed by the least angle between the objective and the side. Find a counterexample to this idea in 3D." I don't really understand what the 2D statement even means, so I don't know where to start.

**Coach:** Let's make the 2D statement precise first.

Consider $\max c^T x$ subject to $a_i^T x \le b_i$, where the feasible region is a polygon. Each side (edge) $i$ has an outward normal vector $a_i$. Let $\theta_i$ be the angle between $c$ and $a_i$:
$$\cos\theta_i = \frac{a_i^T c}{\|a_i\|\,\|c\|}.$$

**2D claim:** the side whose normal has the **smallest angle** to $c$ is one of the sides at the optimal vertex. (If the angle is $0$, that whole side is optimal.)

**Why it's true in 2D.** Picture all the outward normals as directions on a circle, in the same cyclic order as the sides of the polygon. A vertex $v$ is optimal exactly when $c$ lies in the cone spanned by the normals of the two sides meeting at $v$. Those two normals are **neighbors** on the circle, and $c$ sits between them. Any other normal is on the far side of one of them, so it's farther from $c$ in angle. So the closest normal has to be one of the two at the optimal vertex.

In 3D, the normals are points on a **sphere**, and $v$ is optimal when $c$ lies in the cone spanned by the normals of the facets at $v$. Can you see where the "neighbors" argument might break down?

**Student:** Hmm, on a sphere there isn't really a "between two neighbors" like on a circle? But I'm not sure how to turn that into an actual example.

**Coach:** That's the right intuition. On a sphere, the cone at the optimal vertex can be a **long, thin** region. If $c$ sits in the middle of that thin cone, a normal from some *other* facet, just outside the cone, can be closer to $c$ than the cone's own corners are.

Here's a construction to try. Make the origin a vertex with three facets:
$$a_1 = (2, 0, 1),\qquad a_2 = (-2, 0, 1),\qquad a_3 = (0, -1, 1),$$
with constraints $a_i^T x \le 0$, and objective $c = (0, -1, 10)$.

First step: check that the origin is optimal by writing $c = \lambda_1 a_1 + \lambda_2 a_2 + \lambda_3 a_3$ with all $\lambda_i \ge 0$. Can you find the $\lambda$'s?

**Student:** $\lambda_1(2,0,1) + \lambda_2(-2,0,1) + \lambda_3(0,-1,1) = (0,-1,10)$.
- $x$-coordinate: $2\lambda_1 - 2\lambda_2 = 0$, so $\lambda_1 = \lambda_2$.
- $y$-coordinate: $-\lambda_3 = -1$, so $\lambda_3 = 1$.
- $z$-coordinate: $\lambda_1 + \lambda_2 + \lambda_3 = 10$, so $2\lambda_1 = 9$ and $\lambda_1 = 4.5$.

All positive, so the origin is optimal?

**Coach:** Yes. For any feasible $x$,
$$c^T x = 4.5\,a_1^T x + 4.5\,a_2^T x + 1\cdot a_3^T x \le 0 = c^T 0,$$
so the origin is optimal. Since all $\lambda_i > 0$, it's actually the unique optimum.

Now add a fourth constraint:
$$a_4^T x \le 1 \quad\text{with}\quad a_4 = (0, 1, 3), \text{ i.e. } x_2 + 3x_3 \le 1.$$
At the origin this constraint is $0 \le 1$, so it's **not active** there, and the origin stays optimal. Now compute $\cos\theta_i$ for $a_1, a_3, a_4$. ($a_2$ is the same as $a_1$ by symmetry.)

**Student:** $\|c\| = \sqrt{1 + 100} = \sqrt{101} \approx 10.05$.
- $a_1$: $a_1^T c = 0 + 0 + 10 = 10$, $\|a_1\| = \sqrt5 \approx 2.24$, so $\cos\theta_1 = 10/22.47 \approx 0.445$.
- $a_3$: $a_3^T c = -1 + 10 = 9$, $\|a_3\| = \sqrt2 \approx 1.414$, so $\cos\theta_3 = 9/14.21 \approx 0.633$.
- $a_4$: $a_4^T c = -1 + 30 = 29$, $\|a_4\| = \sqrt{10} \approx 3.162$, so $\cos\theta_4 = 29/31.78 \approx 0.913$.

**Coach:** Almost. There's a sign slip in $a_3^T c$: $a_3^T c = 0\cdot 0 + (-1)(-1) + 1\cdot 10 = 1 + 10 = 11$. That gives $\cos\theta_3 = 11/14.21 \approx 0.774$, or $\theta_3 \approx 39.3^\circ$.

It doesn't change the conclusion. The angles are:

| constraint | active at optimum? | $\cos\theta$ | $\theta$ |
|---|---|---|---|
| $a_1$ | yes | $0.445$ | $63.6^\circ$ |
| $a_2$ | yes | $0.445$ | $63.6^\circ$ |
| $a_3$ | yes | $0.774$ | $39.3^\circ$ |
| $a_4$ | **no** | $0.913$ | $24.1^\circ$ |

The facet with the **smallest angle** to $c$ is $a_4$, but it isn't one of the facets at the optimal vertex. That's the counterexample.

One last check: $a_4$ has to be a genuine facet, not a redundant constraint. The point $(0, 1, 0)$ satisfies the first three constraints and makes $x_2 + 3x_3 = 1$ tight, while $(0, 2, 0)$ satisfies the first three but violates it. So it really cuts the region.

**Student:** Oh, I dropped the sign on the $(-1)(-1)$. OK, so $a_4$ has the smallest angle ($24^\circ$), but the optimum is at the origin, where only $a_1, a_2, a_3$ are tight. That's the counterexample.

**Coach:** Exactly. One optional refinement: as written, the feasible region is unbounded (you can send $x_3 \to -\infty$). If you want a bounded polytope, add $-x_3 \le 1$. Its normal $(0,0,-1)$ makes an obtuse angle with $c$, and it isn't active at the origin. With that constraint, $|x_1| \le \frac12$ and $x_3 \le x_2 \le 1 - 3x_3 \le 4$, so everything is bounded, and the counterexample still works.

Final answer:
$$\max\; -x_2 + 10x_3 \quad \text{s.t.}\quad 2x_1 + x_3 \le 0,\ -2x_1 + x_3 \le 0,\ -x_2 + x_3 \le 0,\ x_2 + 3x_3 \le 1,\ -x_3 \le 1.$$
The unique optimum is the origin, but the constraint $x_2 + 3x_3 \le 1$, whose normal makes the smallest angle with $c$, isn't active there.
