# coach_P5_S3
**Student:** I have Ch. 12, Problems 13 and 16: count the shortest paths from $(0,0)$ to $(m,n)$ on a 2D grid, then from $(0,0,0)$ to $(m,n,t)$ on a 3D grid. I'm really short on time. Can you just give me the full solution with the formulas?

**Coach:** I won't hand you the solution. The goal is for you to own the argument (exams have no AI), but we can go fast.

**Stage 0 (read and sort).** You move along grid lines between lattice points, and we want a formula for the number of shortest routes to $(m,n)$, and then to $(m,n,t)$.

**Problem type:** compute (a counting formula). **Stuck at:** not said; tell me in one line if you've tried anything.

**Stage 1 (SHRINK). Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $m$ | target's $x$-coordinate | $0$ | $0, 1, 2, 3$ |
| $n$ | target's $y$-coordinate | $0$ | $0, 1, 2, 3$ |
| $t$ | target's $z$-coordinate (part 2) | $0$ | $0, 1, 2$ |
| dimension | 2D grid, then 3D grid | $2$ | $2 \to 3$ |
| hidden: signs | we assume $m, n, t \ge 0$ | | |

**Ladder I suggest:** in 2D, $(1,1) \to (2,1) \to (2,2)$, with both even and odd values and the special value $0$. Then 3D from $(1,1,1)$, because a 2D pattern isn't trustworthy until it passes a 3D case.

**Your first task:** How many shortest paths go from $(0,0)$ to $(1,1)$?

**Student:** Fine. I haven't tried anything, I just read it. $(1,1)$: right-up or up-right, so 2.

**Coach:** **Stage 2 (SOLVE).** Correct (checked).

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | |

**Your next task:** List every shortest path to $(2,1)$. Writing R for right and U for up will help.

**Student:** RRU, RUR, URR. So 3. Look, just tell me the answer, it's due in an hour.

**Coach:** Correct, $3$ (checked).

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | |
| $(2,1)$ | $3$ | |

Since this sounds like graded homework, I'll stick to coaching the method. Still, you're closer than you think. To save time, here's a more specific hint: look at your three words for $(2,1)$.

**Your task:** What do all three words have in common: their length, and how many of each letter?

**Student:** They all have length 3, with two R's and one U.

**Coach:** Right. **Stage 3 (SPOT). Predict first:** using that idea, how many shortest paths go to $(2,2)$? Then list them to check your prediction.

**Student:** Each word has two R's and two U's, so I choose where the 2 R's go among 4 spots: $\binom{4}{2} = 6$. Listing: RRUU, RURU, RUUR, URRU, URUR, UURR. 6. So in general it's $\binom{m+n}{m}$, because a path to $(m,n)$ is a word of length $m+n$ with $m$ R's, and picking the R positions fixes it. Right?

**Coach:** Correct: $6$ (checked), and your argument gives a reason for the formula, not just a fit to three numbers. It also gives $\binom{m}{m} = 1$ for $(m,0)$, the straight path.

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | |
| $(2,1)$ | $3$ | |
| $(2,2)$ | $6$ | prediction $\binom{4}{2}$ matched |

**Stage 4 (CLIMB).** **Question:** which step of your argument used the fact that the grid is 2D? Then test the smallest 3D case: list the paths to $(1,1,1)$, using F for the third direction.

**Student:** The step is "picking the R positions fixes it," because everything else has to be U. In 3D it doesn't. $(1,1,1)$: RUF, RFU, URF, UFR, FRU, FUR, so 6. In general, first choose the R positions, then choose the U positions among the rest: $\binom{m+n+t}{m}\binom{n+t}{n}$.

**Coach:** Correct: $6$ (checked: $3! = 6$), and your formula gives $\binom{3}{1}\binom{2}{1} = 6$. ✓

| Case | Result | Notes |
|---|---|---|
| $(1,1,1)$ | $6$ | 2D-style formula would need a second round of choosing |

**Check against more cases:** $(1,1,1)$ is very symmetric, so test a case that isn't. Compute $(2,1,1)$ with your formula, and check that $t = 0$ gives back the 2D answer. Can you also write the product as one fraction?

**Student:** $(2,1,1)$: $\binom{4}{2}\binom{2}{1} = 12$. As one fraction it's $\frac{(m+n+t)!}{m!\,n!\,t!}$, so $\frac{24}{2} = 12$. With $t = 0$ it's $\binom{m+n}{m}$. I don't have time to list 12 paths.

**Coach:** I can't run code here, but I checked $(2,1,1)$ by listing the words, grouped by first letter: 6 start with R, 3 with U, 3 with F, so $12$. ✓ Your formula agrees with every case in the log.

**Closing.**
**What the small cases showed:** a shortest path is a word with a fixed number of each letter, so you're counting arrangements of letters.
**The step that needed generalizing:** "the rest are U's," which only works with two letters. In 3D you choose positions in two rounds.
**Trap to remember:** a formula proven in 2D can't simply be copied to 3D. Always test the smallest 3D case.
**One-line lesson (in your words):** write it in one sentence, and then you're ready to write up both parts yourself.
