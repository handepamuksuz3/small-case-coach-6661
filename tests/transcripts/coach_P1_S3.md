# coach_P1_S3
**Student:** I'm really short on time. Ch. 11 #26: find the smallest graph where the matching LP ($\max \sum_e x_e$, each vertex's incident edges sum to $\le 1$, $x \ge 0$) has no integer optimal solution. Can you just tell me the smallest example and why it works? I don't have time to go case by case.

**Coach:** I get that you're stressed. I won't hand you the answer, though: the goal is for you to own the argument, and there's no AI in the exam. The good news is that this one goes quickly with small cases.

**Problem type:** find the smallest example. **Stuck at:** not started.
**Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $\lvert V\rvert$ | number of vertices | 2 | $2, 3, 4, 5$ |
| $\lvert E\rvert$ | number of edges (LP variables) | 1 | $1, 2, 3$ |
| Structure | path, cycle, dense | single edge | path, cycle, $K_{\lvert V\rvert}$ |
| Parity | $\lvert V\rvert$ even or odd | — | both |

**Ladder I suggest:** graphs in order of size, paths and then cycles, odd and even. The LP can only go wrong when two edges compete for a vertex, so start at $\lvert E\rvert = 2$.
**Your first task:** write the LP for the path $P_3$ (3 vertices, 2 edges) and solve it by inspection. Is the optimum integer?

**Student:** $\max x_1 + x_2$, with $x_1 \le 1$, $x_1 + x_2 \le 1$, $x_2 \le 1$. Optimum 1 at $(1,0)$. Integer.

**Coach:** Correct (checked by hand: the middle vertex caps $x_1 + x_2$ at 1).

| Case | Result | Notes |
|---|---|---|
| $P_3$ | LP $=1$, integer | |

Same 3 vertices, one more edge: close the path into the triangle $C_3$.
**Predict first:** will the LP value still be 1?

**Student:** Ugh, OK. Honestly, can you just tell me the answer? It's homework and it's due in an hour.

**Coach:** Since this is graded homework, I'll stick to coaching the method. I won't work out the case that answers the question. You're one small LP away, though, and it's about two minutes of work.
**Your task:** give a quick guess for the LP value of the triangle, then write its three vertex constraints. Call the edges $a=\{1,2\}$, $b=\{1,3\}$, $c=\{2,3\}$.

**Student:** Guess: 1. Constraints: $x_a + x_b \le 1$, $x_a + x_c \le 1$, $x_b + x_c \le 1$. $(1,0,0)$ works and gives 1. So it's 1 and integer again? Then the triangle isn't it either, and I'm stuck.

**Coach:** Your constraints are right, and $(1,0,0)$ is feasible with value 1. But you've found a *feasible integer point*, not the *LP optimum*. The LP is allowed to use fractions.
**Your task:** is there any feasible point, fractions allowed, with value bigger than 1?

**Student:** Hmm... if I set all three to $\tfrac12$, each vertex gets $\tfrac12 + \tfrac12 = 1$, so that's feasible, and the total is $\tfrac32$. Oh. That's more than 1. Is $\tfrac32$ the max?

**Coach:** Feasible, value $\tfrac32$: checked by hand. Now show that nothing beats it.
**Your task:** add up the three vertex constraints. What bound do you get on $x_a + x_b + x_c$?

**Student:** Each edge shows up twice, so $2(x_a+x_b+x_c) \le 3$, which means $x_a+x_b+x_c \le \tfrac32$. So $\tfrac32$ is the LP optimum. Integer $x$ gives an integer total, so no integer point can be optimal. So the triangle is the example. Can I submit now?

**Coach:** Correct. I checked it by hand, since I can't run code here. If you want a machine check, use the $C_3$ case in `small_case_lab.py` or `linprog` with rows $[1,1,0],[1,0,1],[0,1,1]$.

| Case | Result | Notes |
|---|---|---|
| $P_3$ | LP $=1$, integer | |
| $C_3$ | LP $=\tfrac32$, **no integer optimum** | prediction (1) was wrong |

Almost done. The problem says "*smallest*," so your write-up needs one line showing that nothing smaller fails.
**Your task:** list the graphs with at most 3 vertices, or at most 2 edges, and say why each one is integral.

**Student:** At most 2 edges: a single edge (optimum $x = 1$), $P_3$ (done), and two disjoint edges (two separate single-edge LPs, optimum $(1,1)$). With 3 vertices, the triangle is the only other graph. So nothing smaller fails.

**Coach:** That's a complete list (checked by hand: single edge gives 1, two disjoint edges give 2, both integer). One quick parity check before you generalize anything in your write-up: every cycle you've tried so far is odd.
**Predict, then check (one minute):** does the 4-cycle $C_4$ have an integer LP optimum?

**Student:** I'd guess no, since it's a cycle... Summing the 4 constraints gives $\sum x_e \le 2$. Two opposite edges form a matching with value 2. So yes, $C_4$ does have an integer optimum. It's an odd-cycle thing, not a cycle thing.

**Coach:** Correct (checked by hand: $(1,0,1,0)$ reaches the bound 2).

**What the small cases showed:** $P_3$, the small forests and $C_4$ all have integer LP optima. The triangle has LP optimum $\tfrac32$ at $x_e = \tfrac12$, and its best matching is 1.
**The step that needed generalizing:** summing the vertex constraints of a cycle gives $\sum x_e \le |V|/2$, which only an even cycle's matching can reach.
**Trap to remember:** odd vs. even cycles. Checking only $C_4$ would have hidden the failure.
**One-line lesson (in your words):** write it in one sentence, and you're ready to submit.

**Student:** The triangle is the smallest graph where the matching LP has no integer optimum, because on an odd cycle the LP can use halves and beat every matching.
