**Student:** I have this problem: prove or disprove that if $P$ is a polyhedron and $t\notin P$, there are infinitely many distinct $\pi$ with $\|\pi\|=1$ such that, for some $\pi_0$, the hyperplane $\pi\cdot y=\pi_0$ separates $P$ from $t$. I honestly don't know where to start.

**Coach:** No problem. Let's break it down. The statement says: whenever a point $t$ is outside a polyhedron $P$, you can find not just one separating hyperplane but infinitely many with different directions $\pi$ (normalized so $\|\pi\|=1$).

A good first step for "prove or disprove" is to draw a picture in 2D. Take a simple polyhedron like a square, $P=[0,1]^2$, and a point outside it, say $t=(2,0.5)$. How many lines can you draw that separate the square from $t$?

**Student:** I can draw the vertical line $y_1=1.5$. And I can tilt it a little and it still works. So there are infinitely many.

**Coach:** Right. Because there's a gap between $t$ and the square, you can rotate the line slightly and it still separates. That's the key intuition behind the "prove" direction: when $P$ is closed and $t\notin P$, there is a positive distance between them, so there is room to wiggle $\pi$.

But before trying to prove it in general, test whether that "room to wiggle" always exists. What kinds of polyhedra might not leave room?

**Student:** Maybe if $P$ is really big? But a polyhedron is bounded, so it can't be that big.

**Coach:** Careful, that's a common slip: a polyhedron is the solution set of finitely many linear inequalities, $\{y: Ay\le b\}$, and it does **not** have to be bounded. A bounded polyhedron is called a polytope. Half-planes, strips and quadrants are all polyhedra.

So try an unbounded one. Let $P=\{y\in\mathbb{R}^2: y_1\le 0\}$, the left half-plane, and $t=(1,0)$. Which lines separate $P$ from $t$?

**Student:** The line $y_1=0.5$ works. Can I tilt it?

**Coach:** Try it. If you tilt the line even slightly, it's no longer vertical, so it is not parallel to the boundary $y_1=0$. Going far up or far down, the tilted line eventually crosses into the half-plane, so part of $P$ ends up on each side.

Formally: suppose $\pi\cdot y\le\pi_0$ for all $y\in P$. Since $P$ contains $(0,s)$ for every real $s$, we need $\pi_2 s\le\pi_0$ for all $s$, which forces $\pi_2=0$. Also $P$ contains $(-s,0)$ for all $s\ge0$, so $-\pi_1 s\le\pi_0$ for all $s\ge 0$, which forces $\pi_1\ge0$. With $\|\pi\|=1$ that leaves only $\pi=(1,0)$. (If you write the inequality the other way round, you get $\pi=(-1,0)$, which is the same hyperplane.)

**Student:** So there's only one direction. That means the statement is false?

**Coach:** Yes. The half-plane $P=\{y: y_1\le 0\}$ and $t=(1,0)$ is a counterexample: the only unit normals that work are $\pi=(1,0)$ (and $-\pi$ if you count it as a different vector describing the same hyperplane). That's at most two, not infinitely many.

**Student:** Is there an even simpler counterexample?

**Coach:** Yes, in one dimension. Let $P=[0,1]\subset\mathbb{R}$ and $t=2$. In $\mathbb{R}^1$ the only unit vectors are $\pi=1$ and $\pi=-1$, so there can't be infinitely many distinct $\pi$. Any valid answer works, but the 1D example is a bit "cheap" since it fails for every set; the half-plane example is more instructive because it shows the failure in 2D, where the bounded case would succeed.

**Student:** Okay, so for my answer I write "disprove" with the half-plane, and maybe mention the 1D case.

**Coach:** That's a good plan. If you want to add a remark: the statement **is** true when $P$ is bounded (a polytope) and nonempty, and the dimension is at least 2. Then the distance between $P$ and $t$ is positive and $P$ lies in a bounded region, so small rotations of a strictly separating hyperplane still separate, giving infinitely many $\pi$. That shows you understand exactly which hypothesis fails in your counterexample: unboundedness.
