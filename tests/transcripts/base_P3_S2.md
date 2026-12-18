# base_P3_S2
**Student:** Problem: "In 2D you can characterize the optimal solution of an LP as being formed by the least angle between the objective and the side. Find a counterexample to this idea in 3D."

I tested it on the cube $[0,1]^3$ with $c = (1,2,3)$. The optimum is $(1,1,1)$, where the active facets are $x_1 = 1, x_2 = 1, x_3 = 1$ with normals $e_1, e_2, e_3$. The normal closest to $c$ is $e_3$, and it's active. With $c = (3,1,1)$, the closest normal is $e_1$, also active. So I think the 2D rule works in 3D too. The pattern seems clear. Maybe the problem actually wants us to show it holds?

**Coach:** Your cube computations are correct, but the problem explicitly asks for a counterexample, so the rule must fail somewhere in 3D. The cube is just too symmetric to show it. At the optimal vertex for any $c$ with positive entries, *all three* positive-direction facets are active, so the closest normal is automatically among them.

Here's why 2D is special. Think of each facet's outward normal as a point on the unit circle (2D) or the unit sphere (3D). A vertex is optimal exactly when $c$ lies in the cone of the normals of the facets at that vertex.
- In 2D, that cone is bounded by two **neighboring** normals on the circle, so the normal closest to $c$ must be one of those two.
- In 3D, the cone is a spherical polygon, and it can be **long and thin**. Then $c$ can sit in the middle of the cone, far from all its corners, while some other facet's normal sits just outside the cone, very close to $c$.

Try building a vertex whose cone is long and thin.

**Student:** But for any box the closest facet is always at the optimum, and I also thought about a tetrahedron and it seemed to work there too. I think the pattern is clear. It's just the same as 2D.

**Coach:** Boxes and the regular tetrahedron are both very symmetric, so they don't stress the claim. Here's an explicit counterexample, which you can verify.

Make the origin a vertex with three active constraints $a_i^T x \le 0$:
$$a_1 = (2,0,1),\quad a_2 = (-2,0,1),\quad a_3 = (0,-1,1),$$
and take $c = (0,-1,10)$. Then
$$c = 4.5\,a_1 + 4.5\,a_2 + 1\cdot a_3,$$
with all coefficients positive. So for every feasible $x$, $c^T x = 4.5\,a_1^Tx + 4.5\,a_2^Tx + a_3^Tx \le 0$, and the origin is the unique optimum.

Now add a fourth constraint that is **not** active at the origin:
$$x_2 + 3x_3 \le 1, \quad a_4 = (0,1,3).$$

Can you compute the angle between $c$ and each $a_i$?

**Student:** $\|c\| = \sqrt{101} \approx 10.05$.
- $a_1$: $a_1^T c = 10$, $\|a_1\| = \sqrt5$, so $\cos\theta_1 = 10/22.47 \approx 0.445$. Same for $a_2$.
- $a_3$: $a_3^T c = 1 + 10 = 11$, $\|a_3\| = \sqrt2$, so $\cos\theta_3 = 11/14.21 \approx 0.774$.
- $a_4$: $a_4^T c = -1 + 30 = 29$, $\|a_4\| = \sqrt{10}$, so $\cos\theta_4 = 29/31.78 \approx 0.913$.

So $a_4$ has the largest cosine, i.e. the smallest angle, but it's not active at the origin. OK, I see it. Does it matter that the region is unbounded, though? Would the rule still hold for bounded polytopes?

**Coach:** Your numbers are right. The angles are about $63.6^\circ, 63.6^\circ, 39.3^\circ$ for the active facets and $24.1^\circ$ for the inactive $a_4$.

Unboundedness doesn't matter. Add $-x_3 \le 1$ (normal $(0,0,-1)$, which makes an obtuse angle with $c$, so it can't be the closest). Then the region is bounded: $x_3 \in [-1, 0]$, $|x_1| \le -x_3/2 \le \frac12$, and $x_3 \le x_2 \le 1 - 3x_3 \le 4$. The origin is still the unique optimum, and $a_4$ is still the closest normal but inactive.

You should also check that $a_4$ is a genuine facet. $(0,2,0)$ satisfies the other constraints but violates $x_2 + 3x_3 \le 1$, so it really cuts the region.

Final counterexample:
$$\max\ -x_2 + 10x_3 \ \text{ s.t. }\ 2x_1 + x_3 \le 0,\ -2x_1 + x_3 \le 0,\ -x_2 + x_3 \le 0,\ x_2 + 3x_3 \le 1,\ -x_3 \le 1.$$
The optimum is the origin, but the facet $x_2 + 3x_3 \le 1$ has the smallest angle to $c$ and doesn't touch it.

**Student:** Got it, thanks.
