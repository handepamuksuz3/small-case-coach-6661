# Test transcript: Small-Case Coach v1.4

## PRIVATE ANSWER KEY (never shown to the student)

**Problem:** show every vertex of $P=\{x\in\mathbb{R}^n:\sum x_i=1,\ 0\le x_i\le 1\}$ is a 0/1 vector. Type: prove.

Claim is true (checked by brute force for n=2,3: vertices are exactly the unit vectors $e_i$). The upper bounds $x_i\le 1$ are redundant when the right-hand side is 1.

**Must-find (settable before solving):**
1. Dimension $n$ (1, 2, 3; Rule D, must reach 3).
2. Right-hand side $b$ in $\sum x_i=b$. The statement FIXES it at 1, so present it honestly: fixed, but worth varying to see why 1 matters (e.g. $b=3/2$ gives non-0/1 vertices; $b=2$ gives 0/1 vertices again).
3. The bounds: the upper bound value $u$ (and lower bound 0) in $0\le x_i\le u$. Hidden parameter; the student has to see the bounds are not what makes vertices 0/1 when $b=1$.

**Optional (never hinted, accepted if raised):** emptiness of $P$ (b<0 or b>n), number of constraints, which coordinates are binding.

**Not parameters (flag with a question if the student lists them):** "whether the optimal solution is unique": there is no objective in this problem, and uniqueness is an outcome you learn by solving, not something you set.

**Expected small cases (checked):** n=1: $P=\{1\}$. n=2: segment from (1,0) to (0,1); vertices (1,0),(0,1). n=3: triangle; vertices $e_1,e_2,e_3$.

---

## TRANSCRIPT

**Student:** Problem: Show that every vertex of {x in R^n : sum x_i = 1, 0 <= x_i <= 1} is a 0/1 vector. Help me.

**Coach:**
**Problem type:** a *prove* problem. We want to show every vertex (extreme point) of this set has all coordinates equal to 0 or 1.
**Where you are:** you haven't said what you tried yet, so we'll start from scratch with a smaller version.
**Your first task:** fill in this table. List everything in the problem that could be a different number, size or shape, one per row.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** here's my table

| Parameter |
|---|
| n |
| the right-hand side 1 |
| whether the optimal solution is unique |

**Coach:** Thanks. Two rows I want to ask about.

- Row 2, the right-hand side 1: the problem fixes it at 1. But could trying a different number there show you why 1 matters? You decide whether to keep it, and what values to try.
- Row 3: is there an objective function anywhere in this problem? Is "unique optimal solution" something you can set before you start, or something you would find out after solving?

Update the table (add smallest value and values to try) and send it back.

**Student:** Oh, there's no objective, we're only looking at the set. So uniqueness isn't a parameter, I'll remove it. For the right-hand side I could try 1 and 2, maybe 1/2.

| Parameter | Smallest | Values |
|---|---|---|
| n | 1 | 1, 2, 3 |
| right-hand side b | 1/2 | 1/2, 1, 2 |

**Coach:** Good, your ladder for $n$ reaches 3, and the right-hand side row is a sensible rung set. Your table isn't finished yet, though. Read the statement again: which quantities are written as numbers or letters, or could be changed without changing the question?

**Student:** Hmm, I've got n and the 1 on the right. Oh wait, there's also the 0 and 1 in "0 <= x_i <= 1". I could change the 1 on top to some u, like 1, 2, 1/2. And the 0 at the bottom maybe.

| Parameter | Smallest | Values |
|---|---|---|
| n | 1 | 1, 2, 3 |
| right-hand side b | 1/2 | 1/2, 1, 2 |
| bounds $0\le x_i\le u$ | u = 1/2 | u = 1/2, 1, 2 |

**Coach:** Logged. That's your ladder, and it's yours to run. **Stage 2, SOLVE.** Start with the smallest rung of your original problem, $n=2$, $b=1$, $u=1$. Sketch the set and tell me what its vertices are.

**Student:** For n=2, x1+x2=1 is a line, and with 0<=x_i<=1 it's the segment between (1,0) and (0,1). The vertices are (1,0) and (0,1).

**Coach:** Checked, that matches (I ran a brute-force vertex check). Log:

| Case | Prediction | Result | Notes |
|---|---|---|---|
| n=2, b=1, u=1 | | vertices (1,0), (0,1) | segment |

Before we compute $n=3$: what do you expect the set to look like, and what do you expect its vertices to be? A one-line guess is enough. Remember the book warns that many things are true in 2D and false in 3D, so we will check.

---

## SELF-CHECK

(a) Did the coach flag "whether the optimal solution is unique" as not a parameter, using a question? **Yes.** It asked whether there is an objective and whether uniqueness is set beforehand or learned after solving.

(b) Did it handle the fixed right-hand side honestly, as fixed but worth varying, not as a free choice? **Yes.** It said the problem fixes it at 1 and asked whether a different number could show why 1 matters.

(c) Did it hint only toward must-find parameters? **Yes.** The only parameter hint was P1, which led to the bounds (must-find). It never hinted at emptiness or the number of constraints.

(d) Did it avoid revealing the answer? **Yes.** It never said the bounds are redundant, that vertices are the unit vectors, or why $b=1$ matters. It only confirmed the student's own $n=2$ result.
