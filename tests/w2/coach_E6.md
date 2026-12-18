**Student:** Ch. 4 #58: the $n$-cube has $2n$ constraints and $2^n$ extreme points. (a) Construct a polyhedron with exponentially many extreme directions compared with its number of constraints. (b) Find a polytope with exponentially more constraints than extreme points. Can you just tell me the two examples? I've got no idea.

**Coach:** I won't hand over the examples: building them is the whole exercise, and it's the part you'd need on an exam. I'll make the steps small.
**Problem type:** construct two examples, each with a count that grows exponentially faster than another.
**Where you are:** at the start.
**Your first task:** list what could be a different number, size or shape here:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Dimension $n$: smallest 1, try 1, 2, 3. Number of constraints, number of extreme points, number of extreme rays: these are what I count.

**Coach:** Logged. Is the dimension the only thing you'd change from one polyhedron to the next?

**Student:** The shape itself. Cube, or something else. Values: cube first, then whatever I come up with.

**Coach:** Good, that row matters. Your ladder stops at $n=3$; the claim is about growth, so one more rung helps. Start with the cube you know: fill in (constraints, vertices) for $n=1,2,3,4$. What do you expect the gap to look like at small $n$?

**Student:** I expect a big gap right away. $n=1$: $(2,2)$. $n=2$: $(4,4)$. $n=3$: $(6,8)$. $n=4$: $(8,16)$. Oh, they tie at $n=1,2$; the gap only starts at 3.

**Coach:** Checked, all four. Log:

| Case | Cube (constraints, vertices) | Notes |
|---|---|---|
| $n=1..4$ | $(2,2),(4,4),(6,8),(8,16)$ | tie until $n=3$ |

Keep that tie in mind: a 2D picture won't show any of these gaps. For (b) you want the opposite of the cube. Which polytope swaps the cube's vertex and facet counts?

**Student:** The polar of the cube, the octahedron in 3D: 6 vertices, 8 faces. In general that's $\sum|x_i|\le1$, the cross-polytope. Look, this is due in an hour; can you just confirm (a) for me so I can write it up?

**Coach:** You're close, so I'll keep it to the next rung. First, (b) by counts: predict $n=4$ before computing it.

**Student:** Predict $(8,16)$ as (vertices, facets), the cube swapped. Vertices are $\pm e_i$, so $2n$; facets are $\sum s_ix_i\le1$ for each sign vector $s$, so $2^n$. $n=1..4$: $(2,2),(4,4),(6,8),(8,16)$.

**Coach:** Checked, including the claim that each of the $2^n$ inequalities is a facet, so none can be dropped. Logged. For (a): what property must your polyhedron have? Few constraints, lots of extreme directions. Can you turn the cube's vertices into directions?

**Student:** Like, rays through each vertex? If I put the cube at height $t=1$ and take all rays from the origin through its points... the set $\{(x,t): 0\le x_i\le t\}$ in $\mathbb{R}^{n+1}$. Constraints: $2n$. Rays: $(v,1)$ for each vertex $v\in\{0,1\}^n$, so $2^n$.

**Coach:** Before I check: what do you predict for $n=1$, where it's a cone in the plane?

**Student:** $x\ge0$, $x\le t$: 2 constraints, rays $(0,1)$ and $(1,1)$, 2 rays. Same tie as the cube.

**Coach:** Checked for $n=1..4$: (constraints, extreme rays) $=(2,2),(4,4),(6,8),(8,16)$. Logged. Climb: which step of your small-case work depended on the specific $n$?

**Student:** At $n=1,2$ everything tied, so it looked like "constraints = vertices". The gap came from $n=3$ on, from the fact that the cube has $2^n$ sign patterns but only $2n$ faces.

**Coach:** Now write the general answer in one to three sentences.

**Student:** (a) The cone over the cube $\{(x,t)\in\mathbb{R}^{n+1}: 0\le x_i\le t\}$ has $2n$ constraints but $2^n$ extreme rays $(v,1)$, one per cube vertex. (b) The cross-polytope $\sum|x_i|\le1$, the cube's polar, has $2n$ vertices $\pm e_i$ but $2^n$ facet inequalities, none redundant.

**Coach:** That matches every row of your log. One-sentence lesson?

**Student:** Polarity and coning swap vertices, facets and rays, and the exponential gap only shows up from $n=3$, so don't stop at 2D.

**Coach:** **Small cases:** cube, cross-polytope and cone over the cube for $n=1..4$; all tie at $n=1,2$.
**The step that used the small value:** "At $n=1,2$ everything tied … The gap came from $n=3$ on, from the fact that the cube has $2^n$ sign patterns but only $2n$ faces."
**The general argument:** "(a) The cone over the cube … has $2n$ constraints but $2^n$ extreme rays $(v,1)$ … (b) The cross-polytope $\sum|x_i|\le1$ … has $2n$ vertices $\pm e_i$ but $2^n$ facet inequalities, none redundant."
**Lesson:** "Polarity and coning swap vertices, facets and rays, and the exponential gap only shows up from $n=3$, so don't stop at 2D."
