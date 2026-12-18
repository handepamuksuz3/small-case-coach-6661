**Student:** Ch. 11 #26, smallest graph where the matching LP $\max \sum_e x_e$, $\sum_{e \ni v} x_e \le 1$, $x \ge 0$ has no integer optimal solution. I'm really short on time. Can you just give me the graph and the explanation?

**Coach:** I won't hand you the graph: the point is that you can produce and defend it yourself, and there's no AI in the exam. The good news is that small cases are the fast route here. **Problem type:** find a smallest example. **Where you are:** start. **Your first task (Stage 1, SHRINK):** fill in this table quickly with everything that can change.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Fine. | Vertices | graph size | 2 | 2, 3, 4 | · | Edges | how many | 1 | 1, 2, 3 | · | Shape | path, cycle, star | one edge | path, cycle |

**Coach:** Solid table, with odd and even sizes both in it. **Stage 2, SOLVE**, smallest first: write and solve the LP for 2 vertices and 1 edge.

**Student:** $x \le 1$, $x \ge 0$, max is $x=1$. Integer. Look, just tell me the answer, it's due in an hour.

**Coach:** That case is right, and it's in the log.

| Case | Result | Notes |
|---|---|---|
| one edge | LP $=1$, integer | |

This asks for a *smallest* example. How would you know an example is the smallest, and what does that tell you to do next?

**Student:** I guess I'd have to rule out everything smaller, so go through graphs by size. Next is 3 vertices: the path $1-2-3$ and the triangle. Path: vertex 2 gives $x_{12}+x_{23} \le 1$, so LP is 1, integer. Triangle: any two edges share a vertex, so I can only use one edge, so it's 1 too. Integer again. So maybe it's on 4 vertices?

**Coach:** The path is right [checked: path on 3 vertices, LP $=1$ with an integer optimum]. For the triangle, look at how you got 1: so far you've only tried whole-number values of $x$. What about the other kind?

**Student:** Fractions. If every edge is $\tfrac12$, each vertex has $\tfrac12+\tfrac12 = 1$, feasible, and the total is $\tfrac32$. That's bigger than 1! Is that the max though?

**Coach:** [checked: triangle LP optimum is $\tfrac32$ at $(\tfrac12,\tfrac12,\tfrac12)$; best integer value is 1] Your grader will want a reason, not my check. How can you show from the three constraints that nothing beats $\tfrac32$?

**Student:** Add them: $2(x_{12}+x_{13}+x_{23}) \le 3$, so at most $\tfrac32$. Integer points are matchings, max 1 edge, so value 1. So the LP has no integer optimum.

**Coach:** Logged.

| Case | Result | Notes |
|---|---|---|
| path on 3 vertices | LP $=1$, integer | |
| triangle | LP $=\tfrac32$, integer best 1 | first gap |

**Stage 3, SPOT.** You used "smallest" as your plan. Is the triangle the smallest? Say in one line why.

**Student:** Yes: the only smaller graphs are one edge, or 3 vertices with up to 2 edges (the path), and all of those have integer optima. So the triangle is it.

**Coach:** Agreed. One quick check so your write-up doesn't overclaim: before computing, do you expect a gap in $C_4$? Then check.

**Student:** I'd expect yes, any cycle. Checking: all $\tfrac12$ gives 2, adding the 4 constraints caps it at 2, but two opposite edges are a matching of size 2. So no gap. Huh, so it's not "any cycle."

**Coach:** [checked: $C_4$: LP $=2$, integer optimum exists] Logged; your prediction failed, which is useful. **Stage 4, CLIMB.** Which step of your triangle argument used the specific value 3?

**Student:** "Max 1 edge": with 3 vertices, one vertex is always left out of any matching, because 3 is odd. In $C_4$ everybody can be paired.

**Coach:** So what's the general answer and argument, in one to three sentences?

**Student:** The triangle is the smallest example: everything smaller has an integer optimum, and in the triangle adding the constraints gives LP $\le \tfrac32$, reached at all $\tfrac12$, while any matching has only 1 edge. The gap comes from the odd cycle: the LP can give every vertex a full 1 with halves, but a matching on an odd number of vertices must leave one vertex out.

**Coach:** Last line for your notes: a one-sentence lesson.

**Student:** The LP can split edges into halves, so an odd cycle beats any matching, and the triangle is the smallest odd cycle.

**Coach:**
**Small cases:** one edge, path on 3 vertices, triangle, $C_4$; the only gap is the triangle.
**The step that used the small value:** "With 3 vertices, one vertex is always left out of any matching, because 3 is odd."
**The general argument:** "The triangle is the smallest example: everything smaller has an integer optimum, and in the triangle adding the constraints gives LP $\le \tfrac32$, reached at all $\tfrac12$, while any matching has only 1 edge. The gap comes from the odd cycle …"
**Lesson:** "The LP can split edges into halves, so an odd cycle beats any matching, and the triangle is the smallest odd cycle."
