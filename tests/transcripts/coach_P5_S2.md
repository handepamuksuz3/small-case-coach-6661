# coach_P5_S2
**Student:** Ch. 12, Problems 13 and 16: count the shortest paths from $(0,0)$ to $(m,n)$ on a 2D grid, then from $(0,0,0)$ to $(m,n,t)$ on a 3D grid. I think this is pretty simple, so can we go fast?

**Coach:** **Stage 0 (read and sort).** You move along grid lines between lattice points, and we want a formula for the number of shortest routes from the origin to $(m,n)$, and then to $(m,n,t)$.

**Problem type:** compute (a counting formula). **Stuck at:** not said yet; you can tell me as we go.

**Stage 1 (SHRINK). Parameters:**

| Parameter | What it means here | Smallest value that still makes sense | Ladder to try |
|---|---|---|---|
| $m$ | target's $x$-coordinate | $0$ | $0, 1, 2, 3$ |
| $n$ | target's $y$-coordinate | $0$ | $0, 1, 2, 3$ |
| $t$ | target's $z$-coordinate (part 2) | $0$ | $0, 1, 2$ |
| dimension | 2D grid, then 3D grid | $2$ | $2 \to 3$ |
| hidden: signs | we assume $m, n, t \ge 0$ | | |

**Ladder I suggest:** in 2D, $(1,1) \to (2,1) \to (2,2) \to (3,2)$, with both even and odd values and the special value $0$. Then 3D, starting at $(1,1,1)$. Nothing from 2D counts as general until it passes a 3D case.

**Your first task:** How many shortest paths go from $(0,0)$ to $(1,1)$? Sketch it.

**Student:** 2: right-up or up-right. And $(2,1)$ is obviously 3: RRU, RUR, URR. So the number of paths is $m+n$. And in 3D it's $m+n+t$. Done?

**Coach:** **Stage 2 (SOLVE).** Both counts are correct (checked by listing).

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | |
| $(2,1)$ | $3$ | |

**Stage 3 (SPOT).** Two data points can't settle a formula (law of small numbers). For example, $m+n$ and $mn+1$ both give $2$ and $3$ here. We need another case, or a reason.

**Your task:** Use $m+n$ to predict the count for $(2,2)$, then list the paths to check.

**Student:** I think the pattern is clear. Both cases fit $m+n$ perfectly, and adding one step adds one path, which makes sense. Can we move on to the 3D part?

**Coach:** I get that you want to move fast, but this check costs one minute. $m+n$ predicts $4$ for $(2,2)$, and $mn+1$ predicts $5$. They disagree, so one case decides between them, and maybe rules out both. 3D will rest on whatever we conclude here.

**Your task:** List every shortest path to $(2,2)$ as an R/U word.

**Student:** Fine. RRUU, RURU, RUUR, URRU, URUR, UURR. That's 6. OK, so $m+n$ is wrong. 2, 3, 6… Is it $\frac{(m+n)!}{m!\,n!}$? $(1,1)$: $\frac{2}{1} = 2$. $(2,1)$: $\frac{6}{2} = 3$. $(2,2)$: $\frac{24}{4} = 6$. Yes! So it's $\binom{m+n}{m}$. And in 3D it's obviously $\binom{m+n+t}{m}$: same thing, just add $t$.

**Coach:** $6$ is correct (checked: 3 words start with R, 3 with U), and $\binom{m+n}{m}$ matches all three cases (checked).

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | |
| $(2,1)$ | $3$ | |
| $(2,2)$ | $6$ | $m+n$ predicted $4$: ruled out |

But $\binom{m+n}{m}$ is still a guess that fits three points, and the 3D version is a guess on top of a guess. Rule D: no generalizing from 2D alone. First, the 2D reason.

**Your task:** What does a shortest path to $(m,n)$ look like as a word: how long is it, how many of each letter does it have, and what decides which path it is?

**Student:** Length $m+n$, with $m$ R's and $n$ U's. Choose which positions are R and the path is fixed. So $\binom{m+n}{m}$, proven. In 3D it's the same thing, so $\binom{m+n+t}{m}$.

**Coach:** The 2D argument is solid. **Stage 4 (CLIMB).** Look at your argument: "choose which positions are R, and the path is fixed." Why is the path fixed after that? That step is where the 2D-ness lives.

**Your task:** Check your 3D formula on the smallest 3D case. What does $\binom{m+n+t}{m}$ predict for $(1,1,1)$? Then list the paths, using F for the third direction.

**Student:** It predicts $\binom{3}{1} = 3$. Listing: RUF, RFU, URF, UFR, FRU, FUR. That's 6. Huh.

**Coach:** $6$ is correct (checked: three different letters have $3! = 6$ orders). Your 3D formula fails on its very first case.

| Case | Result | Notes |
|---|---|---|
| $(1,1)$ | $2$ | |
| $(2,1)$ | $3$ | |
| $(2,2)$ | $6$ | |
| $(1,1,1)$ | $6$ | $\binom{m+n+t}{m}$ predicted $3$: ruled out |

The step that broke: in 2D, once the R's are placed, the rest **must** be U's. In 3D the rest is a mix of U's and F's.

**Your task:** Fix that step. What do you still have to choose after placing the R's, and how many ways are there to choose it?

**Student:** After placing the $m$ R's, I still have to choose which $n$ of the remaining $n+t$ positions are U's: $\binom{n+t}{n}$. So the total is $\binom{m+n+t}{m}\binom{n+t}{n} = \frac{(m+n+t)!}{m!\,n!\,t!}$. For $(1,1,1)$: $3 \cdot 2 = 6$. ✓

**Coach:** That matches $(1,1,1)$ (checked). Now **check your general argument against every case**, and add one that isn't symmetric. Two checks:
1. Set $t = 0$. Do you get your 2D formula back?
2. Compute $(2,1,1)$ with your formula.

I can't run code here, so check $(2,1,1)$ with this short script instead of trusting either of us:

```python
from itertools import permutations
def count(m, n, t):
    return len(set(permutations("R"*m + "U"*n + "F"*t)))
print(count(2,1,1), count(1,1,1), count(2,2,0))
```

**Student:** With $t = 0$: $\frac{(m+n)!}{m!\,n!\,0!} = \binom{m+n}{m}$. ✓ For $(2,1,1)$: $\frac{4!}{2!\,1!\,1!} = 12$. The script prints `12 6 6`. So it all matches.

**Coach:** Correct (checked: the script agrees with the formula on all three cases, and $t = 0$ gives back the 2D answer).

**Closing.**
**What the small cases showed:** a shortest path is a word with a fixed number of each letter, so counting paths means counting arrangements.
**The step that needed generalizing:** "once the R's are placed, the rest are U's," which is true only with two letters. In 3D you choose positions in two rounds.
**Trap to remember:** you generalized twice from too little: $m+n$ from two cases, and $\binom{m+n+t}{m}$ from 2D alone. Both died on the next case: $(2,2)$ and $(1,1,1)$.
**One-line lesson (in your words):** write it in one sentence.
