# coach_P2_S2
**Student:** Ch. 4 #53! It defines $T(P) = \{\pi : \pi^T x \le 1 \ \forall x \in P\}$ and $C_n = \{x \in \mathbb{R}^n : -1 \le x_i \le 1\}$. Asks for $T(C_2)$, $T(T(C_2))$, then $T(P)$ and $T(T(P))$ for a regular pentagon centered at the origin, then $T(C_3)$. I think $T$ is basically the "polar," right? I'm pretty sure the box is going to map to itself, it's so symmetric. Just want to confirm quickly.

**Coach:** **Stage 0 (read and sort).** $T(P)$ is the set of all $\pi$ whose half-space $\pi^T x \le 1$ contains all of $P$. Yes, in the book this is the polar. The problem is a **compute** problem.

**Problem type:** compute. **Stuck at:** not stuck yet; you have a guess ($T(C_n) = C_n$) to test.

**Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| Dimension $n$ | space $\mathbb{R}^n$ | $n=1$ | $1 \to 2 \to 3$ |
| Number of vertices / sides $k$ of $P$ | square 4, pentagon 5 | 2 (segment in 1D) | 4 (even), 5 (odd) |
| Data values | half-width 1, right-hand side 1 | as given | keep |
| Hidden structure | $P$ bounded, origin in the interior | — | — |

**Ladder I suggest:** $n=1$ (sanity check), $n=2$ (draw), pentagon (odd number of sides), and then $n=3$ before we generalize anything, since many things are true in 2D but false in general.

One question first: **what have you tried so far?** And as your first task: compute $T(C_1)$, where $C_1 = [-1,1]$.

**Student:** Haven't written much yet, I mostly just guessed from symmetry. $n=1$ is trivial: $\pi x \le 1$ for $x = \pm 1$ gives $-1 \le \pi \le 1$, so $T(C_1) = [-1,1] = C_1$. See, $T(C)=C$. I think the pattern is clear: $T(C_n) = C_n$ for all $n$. Can we jump to the pentagon?

**Coach:** $T(C_1) = [-1,1]$ is correct. I can't run code in this chat, so that's a hand check: $\pi = 1$ works, $\pi = 1.01$ fails at $x=1$.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $n=1$ | $T(C_1) = [-1,1] = C_1$ | only the endpoints matter |

But one case can't establish a pattern. That's the "law of small numbers," and 1D is especially weak evidence: in 1D every symmetric interval around $0$ is a segment, so "same shape" is almost automatic. We need $n=2$ before anything else.

**Predict first:** you predict $T(C_2) = C_2$. Logged.
**Your task:** write $\pi^T x \le 1$ for each of the 4 corners of $C_2$, sketch the region in the $(\pi_1,\pi_2)$ plane, and list its vertices.

**Student:** Corners $(\pm1,\pm1)$ give $\pm\pi_1 \pm \pi_2 \le 1$, i.e. $|\pi_1| + |\pi_2| \le 1$. Vertices $(1,0),(0,1),(-1,0),(0,-1)$. OK it's a diamond, so technically not $C_2$, but it's just the square rotated $45°$. So the real pattern is: $T$ rotates by $45°$. Then $T(T(C_2))$ is the square rotated $90°$, which is the square again. The pentagon gets rotated too, so $T(P)$ is a rotated pentagon and $T(T(P)) = P$. And $T(C_3)$ is a rotated cube. I think the pattern is clear, we can wrap up.

**Coach:** Your inequalities and vertices are correct (hand-checked by plugging in each corner). Your prediction "$T(C_2) = C_2$" was wrong, which is worth noticing: the "pattern" from $n=1$ didn't survive one more case.

Before we accept "$T$ rotates by $45°$," one question at a time. Is the diamond only *rotated*, or is it also a different *size*?

**Your task:** compare the distance from the origin to a corner of $C_2$ with the distance from the origin to a vertex of the diamond.

**Student:** Corner of the square $(1,1)$ is at distance $\sqrt{2}$. Diamond vertex $(1,0)$ is at distance $1$. So it's rotated and shrunk by $1/\sqrt{2}$. Fine, rotate and shrink. Still basically the same shape.

**Coach:** Correct. So "$T$ just rotates" was already not quite right. Let's not *argue* $T(T(C_2))$ from a rotation rule; compute it.

**Small-case log:**

| Case | Result | Notes |
|---|---|---|
| $n=1$ | $T(C_1) = C_1$ | |
| $n=2$ | $T(C_2) = \{|\pi_1|+|\pi_2| \le 1\}$, diamond, vertices $(\pm1,0),(0,\pm1)$ | predicted $C_2$: wrong. Rotated $45°$ **and** scaled. Each **corner** of the square produced a **side** of the diamond. |

**Your task:** write $\pi^T x \le 1$ for the 4 vertices of the diamond and say what region you get.

**Student:** $(\pm1,0)$ gives $\pm\pi_1 \le 1$, $(0,\pm1)$ gives $\pm\pi_2 \le 1$. So $-1 \le \pi_i \le 1$, that's $C_2$ exactly. Told you. And pentagon: same thing, $T(P)$ is a pentagon rotated by half the angle between vertices, $36°$, and $T(T(P)) = P$. Then the cube is a rotated cube. Done?

**Coach:** $T(T(C_2)) = C_2$: correct (hand-checked). Pentagon: $T(P)$ is a regular pentagon rotated $36°$, and $T(T(P)) = P$. That's right. Log updated:

| Case | Result | Notes |
|---|---|---|
| $n=2$, diamond | $T(T(C_2)) = C_2$ | diamond's vertices gave the square's sides |
| $n=2$, regular pentagon | $T(P)$: regular pentagon rotated $36°$; $T(T(P)) = P$ | odd $k=5$ behaves like even $k=4$ in 2D |

Not done, though. **Rule D:** we don't generalize from $n=2$ alone. Tovey's warning (end of §2.2) is that "too many things are true in two dimensions but false in general," and your rule "$T$ gives a rotated copy" is exactly the kind of thing that can hold in 2D only. Every pattern you have so far comes from polygons.

**Predict first:** you said "a rotated cube." Logged.
**Your task:** a cube has 8 corners. How many inequalities does $T(C_3)$ have, and how many facets does a cube have?

**Student:** I think the pattern is clear though. Square → rotated square, pentagon → rotated pentagon, it's obviously going to be a rotated cube. Do we really need to do this?

**Coach:** I understand, and in 2D it really does look obvious. But your answer for $T(C_3)$ is part of the problem, so it needs evidence from $n=3$, not from polygons. The check is short: just the two counts I asked for. If they match, your prediction survives.

**Student:** Fine. 8 corners $(\pm1,\pm1,\pm1)$, so 8 inequalities $\pm\pi_1\pm\pi_2\pm\pi_3 \le 1$, none of them redundant by symmetry. So $T(C_3)$ has 8 facets. A cube has 6 facets. Huh. So it can't be a cube. The region is $|\pi_1|+|\pi_2|+|\pi_3| \le 1$, vertices are $(\pm1,0,0),(0,\pm1,0),(0,0,\pm1)$: 6 vertices, 8 facets. That's an octahedron.

**Coach:** Correct (hand-checked: at $(1,0,0)$ the 4 inequalities with $+\pi_1$ are binding; 8 sign patterns give 8 facets). Your prediction failed in 3D.

| Case | Result | Notes |
|---|---|---|
| $n=3$, cube | $T(C_3)$ = octahedron $|\pi_1|+|\pi_2|+|\pi_3| \le 1$, 6 vertices, 8 facets | predicted "rotated cube": wrong |

**Stage 4 (CLIMB).** **Which step of your argument used $n=2$?** What fact about polygons made "rotated copy" look true?

**Student:** I guess that a polygon has the same number of vertices and sides. $T$ turns vertices into facets and facets into vertices. With polygons that swap gives the same kind of shape, so it looked like a rotation. The cube has 8 vertices and 6 facets, so the swap gives 6 vertices and 8 facets, which is the octahedron. And $T(T(P)) = P$ still, it swaps back.

**Coach:** Exactly.

**What the small cases showed:** $T(C_1) = C_1$; $T(C_2)$ is the diamond, $T(T(C_2)) = C_2$; regular pentagon $\to$ regular pentagon rotated $36°$, and $T(T(P)) = P$; $T(C_3)$ is the octahedron.
**The step that needed generalizing:** "$T$ gives a rotated copy." What really holds is "vertices of $P$ ↔ facets of $T(P)$."
**Trap to remember:** "Polar of a shape looks the same" (Ch. 4, Problem 53; §8.4). Also: your pattern changed twice ($n=1$: "$T(C)=C$"; $n=2$: "rotation"), and both versions were wrong.
**One-line lesson (in your words):** Please write one sentence.

**Student:** Don't trust a pattern from 1D or 2D: in 3D the cube's polar is an octahedron because $T$ swaps vertices and facets.
