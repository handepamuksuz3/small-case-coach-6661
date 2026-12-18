## Sample set: 8 ladder cards (verified)

*Every factual claim below is checked by `checks/sample8_checks.py` (32 checks, all pass) or by the hand argument given.*

### Ch. 2 #32 (D): The "least angle" rule in 3D
- **Statement:** In 2D, the optimal vertex of an LP can be characterised by the least angle between the objective vector and a side. Find a counterexample to this idea in 3D.
- **Type:** construct a counterexample.
- **Shrink?** Yes: first understand *why* it holds in 2D, then find the smallest 3D shape where that reason fails.
- **Parameters (answer key):** dimension $n$ — smallest 2 (the rule's home), then 3; number of facets $m$ — in 3D the fewest is 4 (tetrahedron); objective $c$ — direction only; hidden: the precise meaning of the rule (make it exact: "the constraint whose normal makes the smallest angle with $c$ is binding at the optimum of $\max c\cdot x$").
- **Ladder:** $n=2$ polygons (why does it hold?) → $n=3$ cube → $n=3$ tetrahedron.
- **What the rungs show (coach-only):** 2D: the rule never fails (2000 random polygons). The reason: the edge normals go around a circle in order, $c$ lies between the two normals of the optimal vertex, so the closest normal is one of those two. Cube: never fails either (too symmetric). Tetrahedron: each vertex lies on 3 of the 4 facets, so the rule fails exactly when the closest normal belongs to the facet *opposite* the optimal vertex. One verified example: rows $(1,0,1)$, $(2,2,1)$, $(-1,0,-2)$, $(-2,-1,2)$, all $\le 1$, $c=(0,1,2)$: optimum $(-\tfrac{11}{9},\tfrac53,\tfrac19)$ on rows 2–4, closest normal is row 1.
- **Trap:** testing ever-bigger or more symmetric shapes (cubes) instead of asking what the 2D reason needs.
- **Nudges:** H3: *"What property of 2D did the reason for the rule use?"* · H4: *"What is the 3D polytope with the fewest facets?"* · H5: *"At a vertex of your tetrahedron, which facet is missing?"* · H6 idea: in 2D, show why "the closest normal" works using a hexagon picture, then ask what changes on a sphere.
- **Answer key:** the rule fails in 3D; a tetrahedron whose facet closest in angle to $c$ is opposite the optimal vertex.
- **Verification:** `p2_32` (2D: 0 failures in 2000; cube: 0 failures; tetrahedron counterexample).

### Ch. 3 #16 (M): Thurber's bus stop
- **Statement:** Citizens live along a 3-mile road. One alarm wakes everyone at the same moment. Citizen $i$ needs a fixed time $d_i$ to dress and eat, walks at speed $v_i$, and must catch a bus at time $b_i$. Where should the bus stop be so everyone can sleep as late as possible? Formulate as an LP.
- **Type:** formulate.
- **Shrink?** Yes, on the *instance*, never the model (Tovey: don't simplify the model using specific data).
- **Parameters (answer key):** number of citizens $N$ — smallest 1; positions $p_i\in[0,3]$; data $d_i, v_i, b_i$; hidden: what is being maximised (the alarm time $t$, the *latest* everyone can still make it: a max–min, not a sum); the absolute value $|p_i-s|$ in walking time.
- **Ladder:** $N=1$ → $N=2$ (equal data, at the two ends) → $N=3$ (a middle citizen) → unequal data.
- **What the rungs show (coach-only):** $N=1$: stop at the house, $t=b-d$. $N=2$ equal data at 0 and 3: midpoint 1.5. $N=3$ equal data at 0, 0.5, 3: still 1.5, not the median (0.5) or mean (1.17): only the most constrained citizens matter. Unequal slack pulls the stop toward the citizen with less slack (e.g. 1.75). Model: $\max t$ s.t. $t+d_i+(p_i-s)/v_i\le b_i$ and $t+d_i+(s-p_i)/v_i\le b_i$ for all $i$, $0\le s\le 3$. The two linear constraints replace $|p_i-s|$ because both must hold.
- **Trap:** the "median" intuition from minimising total walking distance. This is a bottleneck problem, and $N=3$ with equal data exposes it.
- **Nudges:** H3: *"In your one-citizen case, what exactly are you making as large as possible?"* · H4: *"Try three citizens with identical habits; does the middle one matter?"* · H5: *"Can you write 'walking time $\le$ something' without an absolute value, using two inequalities?"*
- **Answer key:** the LP above (variables $t$, $s$); the absolute value is handled by two constraints per citizen.
- **Verification:** `p3_16` (LP solved for $N=1,2,3$ and unequal data).

### Ch. 4 #16 (E): Sally's two constraints in $\mathbb{R}^3$
- **Statement:** Sally says she has two constraints on $\mathbb{R}^3$ such that the resulting polyhedron is not unbounded. Could she be telling the truth? (#15, its partner: George has 10 distinct constraints on $\mathbb{R}^3$ giving an unbounded polyhedron.)
- **Type:** prove-or-disprove.
- **Shrink?** Yes: the same question with fewer dimensions.
- **Parameters (answer key):** dimension $n$ — smallest 1; number of constraints $m$ — smallest 1; hidden: **the polyhedron may be empty** (the empty set is bounded).
- **Ladder:** $n=1$ with $m=1$, then $m=2$ → $n=2$ with $m=2$, then $m=3$ → $n=3$ with $m=3$, then $m=4$.
- **What the rungs show (coach-only):** a nonempty polyhedron with $m=n$ (or fewer) constraints is always unbounded; with $m=n+1$ it can be bounded (interval, triangle, tetrahedron). Reason: with $m<n$ there is $d\ne0$ with $Ad=0$, a direction you can travel forever. So Sally is truthful **only if her polyhedron is empty**, e.g. $x_1\le0$, $x_1\ge1$. (Ch. 4 #41 asks for the one word that would make her certainly lying: "nonempty"; don't reveal it.) George: yes, e.g. $x_1\ge -k$, $k=1..10$.
- **Trap:** forgetting the empty set; generalising "two constraints are never enough" without asking "never enough for what?".
- **Nudges:** H3: *"What does your rule say in $\mathbb{R}^1$, and is there any set your rule didn't consider?"* · H4: *"In $\mathbb{R}^2$, how many constraints does the smallest bounded polyhedron need?"* · H5: *"Is the empty set bounded?"*
- **Answer key:** yes, but only if the polyhedron is empty; any nonempty polyhedron with 2 constraints in $\mathbb{R}^3$ is unbounded.
- **Verification:** `p4_16` (random $m=n$ systems for $n=1,2,3$ never bounded and nonempty; $m=n+1$ examples bounded; empty example; George example). Hand: $\dim\ker A\ge n-m\ge1$.

### Ch. 4 #53 (M): Polar of the cube
- **Statement:** $T(P)=\{\pi:\pi^Tx\le1\ \forall x\in P\}$, $C_n=[-1,1]^n$. Find $T(C_2)$, $T(T(C_2))$; guess $T$ and $T(T(\cdot))$ of a regular pentagon centred at the origin; find $T(C_3)$.
- **Type:** compute.
- **Shrink?** Yes, the problem itself is a dimension ladder.
- **Parameters (answer key):** dimension $n$ — smallest 1.
- **Ladder:** $n=1$ → $n=2$ → $n=3$.
- **What the rungs show (coach-only):** $n=1$: $T(C_1)=[-1,1]$. $n=2$: $T(C_2)=\{|\pi_1|+|\pi_2|\le1\}$, a diamond (4 vertices, 4 edges); $T(T(C_2))=C_2$. Pentagon: a rotated pentagon; double polar is the original. $n=3$: $T(C_3)=\{|\pi_1|+|\pi_2|+|\pi_3|\le1\}$, the octahedron, 6 vertices and 8 facets, against the cube's 8 vertices and 6 facets.
- **Trap:** in 2D the vertex and facet counts are equal, so "polar = same shape rotated" looks right; students predict a rotated cube.
- **Nudges:** H3: *"Before guessing $n=3$, count something in your $n=2$ answers."* · H4: *"How many vertices and facets does $C_3$ have?"* · H5: *"$T(C_3)$ gets one inequality for each … what of the cube?"*
- **Answer key:** polarity swaps vertices and facets; $T(C_n)$ is the cross-polytope ($2n$ vertices, $2^n$ facets).
- **Verification:** `p4_53` (vertex and facet counts for $n=1,2,3$).

### Ch. 5 #30 (M): Detecting other optimal solutions
- **Statement:** At an optimal, primal-nondegenerate tableau, explain how to detect whether other optimal solutions exist; prove the rule is necessary and sufficient; explain why it is not if the solution is degenerate.
- **Type:** prove + explain.
- **Shrink?** Yes: tiny 2-variable LPs, one nondegenerate and one degenerate.
- **Parameters (answer key):** number of variables $n$ — 2 is enough; number of constraints — enough to make one vertex degenerate (3 binding in 2D); hidden: degenerate vs nondegenerate; objective parallel to an edge or not.
- **Ladder:** a 2D LP with the objective parallel to an edge (nondegenerate) → add a redundant constraint through the optimal vertex (degenerate).
- **What the rungs show (coach-only):** rule: some nonbasic variable has reduced cost 0. Nondegenerate: entering that variable moves a positive step along an edge at the same objective value, so there is another optimum (e.g. $\max x_1+x_2$, $x_1+x_2\le1$). Degenerate: $\max x_1$ s.t. $x_1\le1$, $x_1+x_2\le1$, $x\ge0$; basis $\{x_1,s_2\}$ has $s_2=0$, $x_2$ has reduced cost 0, but the ratio test gives step 0: same point, and the optimum $(1,0)$ is unique. So **sufficiency** fails when degenerate; **necessity** still holds (if all reduced costs are strictly unfavourable, any feasible $x\ne x^*$ is strictly worse).
- **Trap:** using a degenerate example in 2D requires a redundant constraint; that's fine here, but don't conclude degenerate means redundant in general (in 3D it doesn't).
- **Nudges:** H3: *"What does entering a variable with reduced cost 0 do to the objective, and how far can you move?"* · H4: *"Build a 2-variable LP where three constraints pass through the optimal vertex."* · H5: *"In your degenerate example, what does the ratio test give?"*
- **Answer key:** nondegenerate: other optima exist iff some nonbasic reduced cost is 0. Degenerate: a zero reduced cost may lead only to a degenerate pivot (same point), so it doesn't prove another optimum; the converse direction still holds.
- **Verification:** `p5_30` (degenerate basis, reduced costs, step 0, uniqueness by LP). Hand: necessity via $z(x)=z^*+\sum_{j\in N}\bar c_jx_j$ with all $\bar c_j<0$ (max) forces $x_N=0$.

### Ch. 11 #14 (M): TU matrices of size $2\times2$
- **Statement:** Of the 81 $2\times2$ matrices with entries in $\{-1,0,1\}$, how many are totally unimodular?
- **Type:** compute.
- **Shrink?** Yes: $1\times1$ first; it shows which submatrices can fail.
- **Parameters (answer key):** matrix size — smallest $1\times1$; entry set $\{-1,0,1\}$.
- **Ladder:** $1\times1$ → $2\times2$ (→ $3\times3$ as an optional extension: 10155 of 19683).
- **What the rungs show (coach-only):** $1\times1$: all 3 TU, so at $2\times2$ only the determinant can fail. $ad-bc=\pm2$ needs $ad=\pm1$, $bc=\mp1$: $2\cdot2$ ways each sign, 8 matrices. Answer 73.
- **Trap:** None specific; the risk is listing 81 cases by hand.
- **Nudges:** H3: *"Which square submatrices of a $2\times2$ matrix can possibly fail?"* · H4: *"Do the $1\times1$ case first."* · H5: *"When can $ad-bc$ equal 2?"*
- **Answer key:** 73.
- **Verification:** `p11_14` (exhaustive count).

### Ch. 11 #26 (M): Smallest graph with a fractional matching LP
- **Statement:** Give a smallest example of a graph for which the matching LP ($\max\sum_e x_e$, $\sum_{e\ni v}x_e\le1$, $x\ge0$) has no integer optimal solution.
- **Type:** smallest example.
- **Shrink?** Yes: go through graphs in increasing size.
- **Parameters (answer key):** number of vertices $|V|$ — smallest 2; number of edges $|E|$; shape (path, cycle, tree); **parity** of cycle length.
- **Ladder:** $|V|=2$ → $|V|=3$ (path $P_3$, then triangle $C_3$) → $C_4$ → $C_5$.
- **What the rungs show (coach-only):** paths: integral. $C_3$: LP $=\tfrac32$ (all $\tfrac12$), integer 1. $C_4$: 2, integral. $C_5$: $\tfrac52$ vs 2. On $\le3$ vertices the triangle is the only graph with a gap, so it is smallest. General: $C_k$ has LP $k/2$, integer $\lfloor k/2\rfloor$.
- **Trap:** trying only even sizes (or only bipartite graphs) finds nothing.
- **Nudges:** H3: *"All your graphs so far have an even number of vertices, or no cycles. What about the other kind?"* · H4: *"Try the graph with 3 vertices and 3 edges."* · H5: *"Must the LP use whole numbers? What if every edge gets the same value?"*
- **Answer key:** the triangle $K_3$: LP optimum $\tfrac32$ at $x=(\tfrac12,\tfrac12,\tfrac12)$, unique; best matching 1.
- **Verification:** `p11_26` (cycles $C_3$–$C_8$; paths; all graphs on $\le3$ vertices; 4-vertex gaps all contain a triangle).

### Ch. 12 #10 (E): Dijkstra with negative arcs
- **Statement:** Devise a graph with negative arcs but no negative cycles for which Dijkstra's algorithm does not find an optimal solution.
- **Type:** construct a counterexample.
- **Shrink?** Yes: the fewest nodes that can fool it.
- **Parameters (answer key):** number of nodes $|V|$ — smallest 2; arc weights and their signs; hidden: which node becomes permanent first.
- **Ladder:** $|V|=2$ → $|V|=3$.
- **What the rungs show (coach-only):** 2 nodes: Dijkstra is always right (checked exhaustively for weights $-3..3$, no negative cycles). 3 nodes: $s\to a$ (2), $s\to b$ (3), $b\to a$ ($-2$): Dijkstra makes $a$ permanent at 2; the true distance is 1.
- **Trap:** None specific; students often add many nodes. The point is *when a node becomes permanent*.
- **Nudges:** H3: *"When Dijkstra makes a node permanent, what is it assuming about all later paths?"* · H4: *"Can you fool it with 3 nodes?"* · H5: *"Which arc would have to be negative to undo a permanent label?"*
- **Answer key:** a 3-node graph where a node is made permanent before a cheaper path through a negative arc is found.
- **Verification:** `p12_10` (textbook Dijkstra vs Bellman–Ford; exhaustive 2-node check).
