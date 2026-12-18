**Student:** The $n$-cube has $2n$ constraints and $2^n$ extreme points. I need (a) a polyhedron with exponentially many extreme directions compared with its number of constraints, and (b) a polytope with exponentially more constraints than extreme points. Can you just give me the answers?

**Coach:** Sure. For (a), take the cone over the cube: $C = \{(x, t) \in \mathbb{R}^{n+1} : -t \le x_i \le t \text{ for } i = 1, \dots, n\}$. For (b), take the cross-polytope $Q = \{x \in \mathbb{R}^n : \sum_i |x_i| \le 1\}$. Let me explain why each works so you can justify it. For (a), how many constraints does $C$ have?

**Student:** Two per coordinate, so $2n$.

**Coach:** Right. Now, the slice of $C$ at $t = 1$ is exactly the cube $[-1, 1]^n$. Each extreme ray of $C$ goes through one vertex of that slice. So the extreme directions are $(s, 1)$ with $s \in \{-1, 1\}^n$. How many are there?

**Student:** $2^n$. So $2n$ constraints and $2^n$ extreme directions.

**Coach:** Exactly. To argue they are extreme: at $(s, 1)$, the $n$ constraints $s_i x_i \le t$ are tight and linearly independent, which is $n$ independent tight constraints in $\mathbb{R}^{n+1}$, the right number for an extreme ray of a pointed cone. (It's pointed because $t \ge |x_i| \ge 0$: if $(x,t)$ and $-(x,t)$ are both in $C$ then $t = 0$ and $x = 0$.)

**Student:** Okay. And for (b), why does the cross-polytope have so many constraints?

**Coach:** Written with linear inequalities, $\sum_i |x_i| \le 1$ becomes $\sum_i s_i x_i \le 1$ for every sign vector $s \in \{-1, 1\}^n$. How many is that, and what are the vertices?

**Student:** $2^n$ inequalities. The vertices are... $\pm e_i$?

**Coach:** Right, $2n$ vertices. Each of the $2^n$ inequalities is a facet: for a fixed $s$, the face $\sum_i s_i x_i = 1$ contains the $n$ affinely independent vertices $s_1 e_1, \dots, s_n e_n$, so it has dimension $n - 1$. So none can be dropped, and any description needs at least $2^n$ inequalities.

**Student:** It's due in an hour, can you just write the final answer out?

**Coach:** Here's a clean version:

(a) Let $C = \{(x, t) \in \mathbb{R}^{n+1} : x_i - t \le 0,\ -x_i - t \le 0,\ i = 1, \dots, n\}$. It has $2n$ constraints. $C$ is a pointed cone, and its intersection with $t = 1$ is the cube $[-1, 1]^n$, so its extreme rays are the directions $(s, 1)$, $s \in \{-1, 1\}^n$: $2^n$ extreme directions against $2n$ constraints.

(b) Let $Q = \{x \in \mathbb{R}^n : \sum_i s_i x_i \le 1 \ \forall s \in \{-1, 1\}^n\}$, the cross-polytope. Its extreme points are $\pm e_1, \dots, \pm e_n$, which is $2n$ points. Each of its $2^n$ inequalities defines a facet (it contains the $n$ affinely independent vertices $s_i e_i$), so every inequality description has at least $2^n$ constraints.

Notice the two are related: the cross-polytope is the polar of the cube, which swaps vertices and facets.

**Student:** Great, thanks!

**Coach:** Good luck with the submission. If you have a minute, sketch the case $n = 2$ for each (a square cone and a diamond); it makes the counting easy for a grader to see.
