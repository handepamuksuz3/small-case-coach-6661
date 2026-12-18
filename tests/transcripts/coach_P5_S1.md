# coach_P5_S1
**Student:** Hi. I'm working on Ch. 12, Problems 13 and 16. The first part asks how many shortest paths there are from $(0,0)$ to $(m,n)$ on a 2D grid, and the second part asks the same thing from $(0,0,0)$ to $(m,n,t)$ on a 3D grid. I honestly don't know where to start. I'm not even sure what a "shortest path" looks like on a grid.

**Coach:** **Stage 0 (read and sort).** On the integer grid you move along grid lines from one lattice point to a neighboring one. We want a formula for the number of shortest routes from the origin to $(m,n)$, and then the same for $(m,n,t)$ in 3D.

**Problem type:** compute (a counting formula). **Stuck at:** the very start, including what a shortest path looks like.

**Stage 1 (SHRINK). Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $m$ | target's $x$-coordinate | $0$ | $0, 1, 2, 3$ |
| $n$ | target's $y$-coordinate | $0$ | $0, 1, 2, 3$ |
| $t$ | target's $z$-coordinate (part 2) | $0$ | $0, 1, 2$ |
| dimension | 2D grid, then 3D grid | $2$ | $2 \to 3$ |
| hidden: signs | we assume $m, n, t \ge 0$ | | |

**Ladder I suggest:** stay in 2D and grow the target: $(1,1) \to (2,1) \to (2,2) \to (3,2)$, with both even and odd values and the special value $0$. Then go to 3D, starting from $(1,1,1)$. Don't trust anything from 2D alone until it survives the 3D case.

**Your first task:** Draw the grid square from $(0,0)$ to $(1,1)$. How long is a shortest path, and how many shortest paths are there?

**Student:** OK, I drew a little square. A shortest path has length 2. You can go right then up, or up then right. So 2 paths.

**Coach:** **Stage 2 (SOLVE).** Correct (checked: with one step right and one step up there are only two orders).

Small-case log:

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | length $2$ |

**Your next task:** Draw the grid from $(0,0)$ to $(2,1)$. List every shortest path.

**Student:** The length is 3 now. Writing R for right and U for up: RRU, RUR, URR. So 3 paths.

**Coach:** Correct (checked by listing: those are all three).

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | length $2$ |
| $(2,1)$ | $3$ | length $3$; R/U words |

**Stage 3 (SPOT). Predict first:** how many shortest paths go to $(2,2)$? Write your guess down, then list them to check.

**Student:** Hmm. $(1,1)$ gave 2 and $(2,1)$ gave 3, so I'd guess $(2,2)$ gives 4. Listing: RRUU, RURU, RUUR, URRU, UURR. That's 5. So my guess was wrong, it's 5.

**Coach:** Prediction noted: $4$. But the count of $5$ isn't right. I count one more path. Try listing them systematically: first all the paths that start with R, then all the paths that start with U.

**Student:** Start with R: RRUU, RURU, RUUR. Start with U: URRU, URUR, UURR. Oh, I forgot URUR. So it's 6.

**Coach:** Correct, $6$ (checked: 3 start with R, 3 start with U).

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | length $2$ |
| $(2,1)$ | $3$ | length $3$ |
| $(2,2)$ | $6$ | predicted $4$; first listing missed URUR |

Look at what your systematic listing did. After the first R, the rest of the path goes from $(1,0)$ to $(2,2)$. **Question:** which case already in your log has the same count as that, and what does this say about how $(2,2)$ is built from smaller cases?

**Student:** From $(1,0)$ to $(2,2)$ is 1 step right and 2 up, so it's like $(1,2)$. That should be 3, the same as $(2,1)$ with the directions swapped. And the paths that start with U are also 3. So $N(2,2) = N(1,2) + N(2,1)$. In general $N(m,n) = N(m-1,n) + N(m,n-1)$? That's how Pascal's triangle works! So is it a binomial coefficient, like $\binom{m+n}{m}$? $\binom{2}{1} = 2$, $\binom{3}{2} = 3$, $\binom{4}{2} = 6$. It fits.

**Coach:** Nice: the recurrence is a real find. A warning, though (law of small numbers): three values like $2, 3, 6$ can fit many formulas. So we need one more case **or** a reason the formula must hold. Let's go for the reason.

**Your task:** A shortest path to $(m,n)$ is a word made of R's and U's. How long is the word, how many R's and U's does it have, and what decides which path it is? Then check your formula on the special value $(m,0)$.

**Student:** The word has length $m+n$, with exactly $m$ R's and $n$ U's. Once I pick which of the $m+n$ positions are R's, the rest are U's, so the path is fixed. That gives $\binom{m+n}{m}$. For $(m,0)$: $\binom{m}{m} = 1$, which makes sense because the only path is straight to the right.

**Coach:** That is a full argument for 2D (checked against every case in the log: $2, 3, 6$, and $1$ for $(m,0)$).

**Stage 4 (CLIMB).** Part 2 moves to 3D, and Rule D says not to trust 2D alone anyway. **Question 1:** which step of your argument used the fact that the grid is 2D?

Then the smallest real 3D case: **predict first** how many shortest paths go to $(1,1,1)$, then list them.

**Student:** The step was "the rest are U's." In 2D there are only two letters, so once the R's are placed, everything is fixed. In 3D there's a third direction; call it F. For $(1,1,1)$, if I just copied $\binom{m+n+t}{m}$ I'd predict $\binom{3}{1} = 3$. Listing: RUF, RFU, URF, UFR, FRU, FUR. That's 6, so my prediction was wrong.

**Coach:** Correct, $6$ (checked: three different letters can be ordered in $3! = 6$ ways).

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | |
| $(2,1)$ | $3$ | |
| $(2,2)$ | $6$ | predicted $4$ |
| $(m,0)$ | $1$ | special value $0$ |
| $(1,1,1)$ | $6$ | copying the 2D formula predicted $3$ |

**Question 2:** what should replace "the rest are U's" in 3D? In 2D you chose positions in one round. Try choosing in two rounds. Then test your formula on $(2,1,1)$: compute it from your formula **and** by listing.

**Student:** First choose the $m$ positions for R out of $m+n+t$: that's $\binom{m+n+t}{m}$. Then choose the $n$ positions for U among the $n+t$ positions left: $\binom{n+t}{n}$. The rest are F. So the count is $\binom{m+n+t}{m}\binom{n+t}{n} = \frac{(m+n+t)!}{m!\,n!\,t!}$. For $(2,1,1)$: $\binom{4}{2}\binom{2}{1} = 6 \cdot 2 = 12$. Listing: RRUF, RRFU, RURF, RUFR, RFRU, RFUR, URRF, URFR, UFRR, FRRU, FRUR, FURR. That's 12. And $(1,1,1)$ gives $\frac{3!}{1} = 6$. ✓

**Coach:** Correct (checked: the 12 words split as 6 starting with R, 3 with U, 3 with F, and the formula agrees with every case in the log; with $t = 0$ it reduces to $\binom{m+n}{m}$).

**Closing.**
**What the small cases showed:** a shortest path is a word with a fixed number of each direction letter, so counting paths means counting arrangements of letters.
**The step that needed generalizing:** "the rest are U's," which only works with two letters. In 3D you choose positions in two rounds.
**Trap to remember:** a formula that fits 2D (and three data points) can fail in 3D. Copying $\binom{m+n+t}{m}$ predicted $3$ for $(1,1,1)$, but the answer is $6$.
**One-line lesson (in your words):** write it in one sentence.
