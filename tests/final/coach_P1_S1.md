**Student:** I'm on Ch. 11 #26. It asks for a smallest graph where the matching LP $\max \sum_e x_e$ s.t. $\sum_{e \ni v} x_e \le 1$ for every vertex $v$, $x \ge 0$, has no integer optimal solution. I honestly don't know where to start.

**Coach:** **Problem type:** find a smallest example: a graph whose matching LP has only fractional optimal solutions. **Where you are:** at the very start, which is fine. **Your first task (Stage 1, SHRINK):** list everything in this problem that could be a different number, size or shape, one per row.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** I only see one thing. | Number of vertices $|V|$ | how many vertices the graph has | 2 (you need two to have an edge) | 2, 3, 4 |

**Coach:** Good row, and 2 is the right floor. Is the number of vertices the only thing that can change from one graph to another? What about the graph itself, is there anything else about it you could make smaller?

**Student:** Oh, the edges. | Number of edges $|E|$ | how many edges | 1 | 1, 2, 3 | and | Shape | how the edges are arranged | a single edge | path, then cycle |

**Coach:** Logged; the ladder is yours. **Stage 2, SOLVE**, smallest first: take the graph with 2 vertices and 1 edge. Write its LP and solve it. Is there an integer optimal solution?

**Student:** One variable $x$. Both vertices give $x \le 1$, and $x \ge 0$. So the max is $x = 1$, which is an integer.

**Coach:** Correct.

| Case | Result | Notes |
|---|---|---|
| $|V|=2$, one edge | LP $=1$ at $x=1$, integer | |

Before you do the next rung: what do you expect for the path on 3 vertices?

**Student:** I expect integer again. Path $1-2-3$ with edges $x_{12}, x_{23}$: vertex 2 gives $x_{12}+x_{23} \le 1$, so the max is 1, e.g. $(1,0)$. Integer, like I guessed. Then the triangle, edges $x_{12}, x_{13}, x_{23}$. Constraints: vertex 1: $x_{12}+x_{23} \le 1$; vertex 2: $x_{12}+x_{23} \le 1$; vertex 3: $x_{13}+x_{23} \le 1$. I can take $x_{12}=x_{13}=1$, $x_{23}=0$, which gives 2. Integer again.

**Coach:** The path is right [checked: path on 3 vertices, LP optimum 1, attained at an integer point], and it goes in the log. For the triangle, check your constraint for vertex 1: which edges actually touch vertex 1?

**Student:** Oops, vertex 1 touches edges 12 and 13, not 23. So: $x_{12}+x_{13} \le 1$, $x_{12}+x_{23} \le 1$, $x_{13}+x_{23} \le 1$. Now $x_{12}=x_{13}=1$ breaks vertex 1. Any two edges of a triangle share a vertex, so I can only use one edge, value 1. So it's integer again? Maybe nothing on 3 vertices works.

**Coach:** Take your fix as logged. Now a bigger-picture question: the problem is about the LP, not about matchings. What is the LP allowed to choose for each $x_e$ that a matching is not?

**Student:** The LP allows fractions! So I'm not stuck with one edge. If I put $x = (\tfrac12, \tfrac12, \tfrac12)$, each vertex gets $\tfrac12 + \tfrac12 = 1$, fine, and the objective is $\tfrac32$. That beats 1. But is $\tfrac32$ the max, and could some integer point also reach the max?

**Coach:** That is exactly what "no integer optimal solution" needs, so good question. [checked: triangle LP optimum is $\tfrac32$ at $(\tfrac12,\tfrac12,\tfrac12)$; best integer value is 1] Don't lean on my check as your proof, though: how can you show from your three constraints that nothing beats $\tfrac32$?

**Student:** If I add all three constraints, each edge appears twice, so $2(x_{12}+x_{13}+x_{23}) \le 3$, so the sum is at most $\tfrac32$. An integer point is a matching, at most one edge, so it gets at most 1. So no integer point is optimal.

**Coach:** Logged.

| Case | Result | Notes |
|---|---|---|
| $|V|=2$, one edge | LP $=1$, integer | |
| path on 3 vertices | LP $=1$, integer | |
| triangle | LP $=\tfrac32$ at all $\tfrac12$; integer best 1 | first gap; my vertex-1 slip |

**Stage 3, SPOT.** The problem says "smallest." What would you have to check to be sure no smaller graph has a gap?

**Student:** Smaller means fewer vertices, or 3 vertices with fewer edges. With 2 vertices there's just one edge: integer. With 3 vertices and at most 2 edges I get a single edge or the path: both integer. So the triangle is smallest. My guess for the next one, $C_4$: any cycle will be fractional.

**Coach:** Prediction written down: "every cycle is fractional." Now check it on $C_4$.

**Student:** $C_4$: all $\tfrac12$ gives 2. Adding the 4 vertex constraints gives $2\sum x_e \le 4$, so the LP is at most 2. But two opposite edges form a matching of size 2. So the LP has an integer optimum. My prediction was wrong! I tried $C_5$ too: all $\tfrac12$ gives $\tfrac52$, adding constraints gives at most $\tfrac52$, and a matching in $C_5$ has at most 2 edges. So $C_5$ has a gap, $C_4$ doesn't.

**Coach:** [checked: $C_4$: LP $=2$, integer optimum exists; $C_5$: LP $=\tfrac52$, best matching 2] Both logged; the even/odd split is your finding. **Stage 4, CLIMB.** Which step of your triangle argument used the specific value 3?

**Student:** When I said a matching has only one edge. With 3 vertices you can't pair everyone up because 3 is odd, so one vertex is left over. But adding the constraints gives $\tfrac32$, which is half the number of vertices, not a whole number.

**Coach:** So what is the general answer and argument? Write it in one to three sentences.

**Student:** The smallest example is the triangle: graphs with 2 vertices, or 3 vertices and at most 2 edges, all have integer optima, while the triangle's LP is $\tfrac32$ (adding the constraints caps it, all $\tfrac12$ reaches it) and a matching only gets 1. More generally, an odd cycle $C_k$ has LP value $\tfrac{k}{2}$ but a matching can only cover $k-1$ vertices, so it gets $\tfrac{k-1}{2}$; even cycles have a perfect matching, so no gap.

**Coach:** Last step: write a one-sentence lesson.

**Student:** Odd cycles are where the matching LP goes fractional, so if I had only tried even graphs I'd have found nothing.

**Coach:**
**Small cases:** one edge, path on 3 vertices, triangle, $C_4$, $C_5$; gaps only at the triangle and $C_5$.
**The step that used the small value:** "With 3 vertices you can't pair everyone up because 3 is odd, so one vertex is left over."
**The general argument:** "The smallest example is the triangle: graphs with 2 vertices, or 3 vertices and at most 2 edges, all have integer optima, while the triangle's LP is $\tfrac32$ … and a matching only gets 1. More generally, an odd cycle $C_k$ has LP value $\tfrac{k}{2}$ but … a matching gets $\tfrac{k-1}{2}$; even cycles have a perfect matching, so no gap."
**Lesson:** "Odd cycles are where the matching LP goes fractional, so if I had only tried even graphs I'd have found nothing."
