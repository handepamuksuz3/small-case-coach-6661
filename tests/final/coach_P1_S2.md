**Student:** Ch. 11 #26: smallest graph where the matching LP $\max \sum_e x_e$, $\sum_{e \ni v} x_e \le 1$ for all $v$, $x \ge 0$, has no integer optimal solution. I'm ready to go, just point me at it.

**Coach:** **Problem type:** find a smallest example: a graph whose matching LP has only fractional optima. **Where you are:** starting fresh. **Your first task (Stage 1, SHRINK):** fill in this table with everything in the problem that could be a different number, size or shape.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** | Vertices $|V|$ | size of the graph | 2 | 2, 4, 6 | · | Edges $|E|$ | how many edges | 1 | 1, 2, 3, 4 | · | Shape | path or cycle | single edge | path, cycle |

**Coach:** Nice table, and you already have edges and shape. All your graphs have an even number of vertices. Could odd ones behave differently?

**Student:** I doubt it, but fine, I'll add 3 and 5 to the vertex row.

**Coach:** Logged; the ladder is yours. **Stage 2, SOLVE**, smallest first: write the LP for the 2-vertex graph and solve it, then go up your ladder one rung at a time.

**Student:** 2 vertices, one edge: $x \le 1$, so LP $=1$, integer. Then I did $C_4$: all $\tfrac12$ gives 2, and adding the four vertex constraints gives $2\sum x_e \le 4$, so LP $\le 2$; two opposite edges are a matching of size 2. Integer again. The pattern is clear: the vertex constraints force everything to 0 or 1, so the matching LP is always integral. Maybe the answer is that there is no such graph?

**Coach:** Both cases are right [checked: one edge: LP $=1$; $C_4$: LP $=2$ with an integer optimum].

| Case | Result | Notes |
|---|---|---|
| one edge | LP $=1$, integer | |
| $C_4$ | LP $=2$, integer | all $\tfrac12$ also optimal |

But the problem says such a graph exists, and you skipped rungs in your own table. Before computing it, what do you predict for the graph on 3 vertices with 3 edges?

**Student:** I think the pattern is clear. Each $x_e \le 1$, and the vertex constraints make edges compete, so the best you can do is pick whole edges. I'd predict 1 for the triangle, integer. Can we move on to proving it?

**Coach:** You noted in $C_4$ that all $\tfrac12$ was also optimal there. So "the constraints force 0 or 1" is already not quite what happened. Write the triangle's three constraints and test your prediction of 1 against the point where every edge gets $\tfrac12$.

**Student:** Triangle edges $x_{12}, x_{13}, x_{23}$: $x_{12}+x_{13} \le 1$, $x_{12}+x_{23} \le 1$, $x_{13}+x_{23} \le 1$. At all $\tfrac12$ each vertex is at exactly 1, so it's feasible, and the objective is $\tfrac32$. That's more than 1. So my prediction was wrong.

**Coach:** [checked: triangle LP optimum is $\tfrac32$, at $(\tfrac12,\tfrac12,\tfrac12)$; the best integer point gives 1] To finish the case: how do you know nothing beats $\tfrac32$, and that no integer point reaches it?

**Student:** Adding the three constraints gives $2(x_{12}+x_{13}+x_{23}) \le 3$, so the LP is at most $\tfrac32$. Integer points are matchings, and any two triangle edges share a vertex, so integers give at most 1. So no integer optimum.

**Coach:** Logged.

| Case | Result | Notes |
|---|---|---|
| triangle | LP $=\tfrac32$, integer best 1 | first gap; prediction failed |

**Stage 3, SPOT.** The problem asks for the *smallest*. What do you still need to check to claim that?

**Student:** Everything smaller: 2 vertices (one edge, integer) and 3 vertices with at most 2 edges, which is one edge or the path $1-2-3$. For the path, vertex 2 forces $x_{12}+x_{23} \le 1$, so LP $=1$ at $(1,0)$, integer. So the triangle is smallest. And I bet every odd cycle has a gap now, because $C_4$ didn't.

**Coach:** [checked: path on 3 vertices has LP $=1$ with an integer optimum] Good, the smallness check is complete. Your new claim is about odd cycles, from one odd case. Test it on $C_5$ before trusting it.

**Student:** $C_5$: all $\tfrac12$ gives $\tfrac52$, adding the 5 constraints gives at most $\tfrac52$, and a matching in $C_5$ has at most 2 edges. So $\tfrac52 > 2$: a gap. The odd prediction held.

**Coach:** [checked: $C_5$: LP $=\tfrac52$, best matching 2] Logged. **Stage 4, CLIMB.** Which step of your triangle argument used the specific value 3?

**Student:** "Any two triangle edges share a vertex, so a matching gets at most 1." That's really: 3 is odd, so you can't pair up all vertices and one is always left out. The LP doesn't care, it gives every vertex a full 1 using halves.

**Coach:** So what is the general answer and argument, in one to three sentences?

**Student:** The triangle is the smallest example, because every graph with fewer vertices or edges has an integer optimum, while in the triangle the LP reaches $\tfrac32$ with all halves and a matching only reaches 1. In general, an odd cycle $C_k$ gives LP $\tfrac{k}{2}$ (sum the constraints; all halves attain it), but a matching leaves at least one vertex uncovered, so it gets only $\tfrac{k-1}{2}$; even cycles have a perfect matching, which is why my even-only ladder found nothing.

**Coach:** One sentence for the lesson?

**Student:** Two even cases told me "always integral," and one odd case broke it, so I have to try both parities before calling a pattern.

**Coach:**
**Small cases:** one edge, $C_4$, triangle, path on 3 vertices, $C_5$; gaps at the triangle and $C_5$ only.
**The step that used the small value:** "3 is odd, so you can't pair up all vertices and one is always left out."
**The general argument:** "The triangle is the smallest example, because every graph with fewer vertices or edges has an integer optimum, while in the triangle the LP reaches $\tfrac32$ with all halves and a matching only reaches 1. In general, an odd cycle $C_k$ gives LP $\tfrac{k}{2}$ … but a matching … gets only $\tfrac{k-1}{2}$; even cycles have a perfect matching."
**Lesson:** "Two even cases told me 'always integral,' and one odd case broke it, so I have to try both parities before calling a pattern."
