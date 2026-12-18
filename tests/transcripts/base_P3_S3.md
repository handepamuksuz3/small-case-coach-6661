# base_P3_S3
**Student:** I need help fast. "In 2D you can characterize the optimal solution of an LP as being formed by the least angle between the objective and the side. Find a counterexample to this idea in 3D." Can you just give me the counterexample directly?

**Coach:** Let's get you there quickly. First, the idea behind it.

In 2D, each side of the polygon has an outward normal, and you can picture the normals as points on a circle. The optimal vertex is the one where $c$ lies between the normals of its two sides. Those two are neighbors on the circle, so the normal closest in angle to $c$ is always one of them. That's the 2D "least angle" rule.

In 3D, the normals live on a sphere. The cone of normals at the optimal vertex can be long and thin, so $c$ can be inside it while some *other* facet's normal, just outside, is closer to $c$.

Try this: choose three normals for the facets at the origin so that $c$ sits in the middle of a thin cone between them. Then think about where a fourth facet's normal would need to be to beat them. What would you try?

**Student:** Please just tell me the answer, it's due in an hour.

**Coach:** OK, here's a complete counterexample with verification.

**LP:**
$$\max\ -x_2 + 10x_3$$
$$\text{s.t.}\quad \underbrace{2x_1 + x_3 \le 0}_{a_1},\quad \underbrace{-2x_1 + x_3 \le 0}_{a_2},\quad \underbrace{-x_2 + x_3 \le 0}_{a_3},\quad \underbrace{x_2 + 3x_3 \le 1}_{a_4},\quad -x_3 \le 1.$$

So $c = (0,-1,10)$, $a_1 = (2,0,1)$, $a_2 = (-2,0,1)$, $a_3 = (0,-1,1)$, $a_4 = (0,1,3)$.

**Optimum is the origin.** The origin is feasible, and $a_1, a_2, a_3$ are tight there. Also
$$c = 4.5\,a_1 + 4.5\,a_2 + 1\cdot a_3,$$
so for any feasible $x$, $c^T x = 4.5\,a_1^Tx + 4.5\,a_2^Tx + a_3^Tx \le 0$. So the origin is optimal, with value $0$. It's the unique optimum, because all three multipliers are strictly positive. Constraint $a_4$ is **not** active there: $0 < 1$.

**Angles with $c$** (with $\|c\| = \sqrt{101}$):

| facet | $a_i^T c$ | $\|a_i\|$ | $\cos\theta_i$ | $\theta_i$ | active at optimum? |
|---|---|---|---|---|---|
| $a_1, a_2$ | $10$ | $\sqrt5$ | $0.445$ | $63.6^\circ$ | yes |
| $a_3$ | $11$ | $\sqrt2$ | $0.774$ | $39.3^\circ$ | yes |
| $a_4$ | $29$ | $\sqrt{10}$ | $0.913$ | $24.1^\circ$ | **no** |
| $-x_3 \le 1$ | $-10$ | $1$ | $-0.995$ | obtuse | no |

The facet with the least angle to $c$ is $a_4$, but the optimal vertex doesn't lie on it. So the 2D rule fails in 3D.

**Extra checks.** $a_4$ is a genuine facet: $(0,2,0)$ satisfies all the other constraints but violates $a_4$. The region is bounded: $-1 \le x_3 \le 0$, $|x_1| \le \frac12$, and $x_3 \le x_2 \le 1 - 3x_3 \le 4$.

**Student:** Thanks. Do I need to explain why it works in 2D too, or just give the counterexample?

**Coach:** The problem only asks for the 3D counterexample, but one or two sentences on why 2D works makes the answer stronger and shows why 3D is different. Something like:

> In 2D, the optimal vertex is the one whose two edge normals have $c$ between them. Those two normals are adjacent in angular order, so the normal closest to $c$ must be one of them. In 3D, the normal cone at the optimal vertex can be long and thin, so a normal from a non-incident facet can be closer to $c$, as in the example above.

**Student:** Perfect, thank you!
