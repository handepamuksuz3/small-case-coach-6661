**Student:** Ch. 15 #16: $x_1,x_2,x_3,y$ are binary. Write constraints so that $y=1$ if and only if $x_1\le x_2\le x_3$. I don't really know where to start with these "iff" ones.

**Coach:** **Problem type:** formulate a model: linear constraints on binary variables that force the right $y$.
**Where you are:** at the start.
**Your first task:** even in a formulation problem, it helps to shrink the *instance* to test ideas, while the final model stays general. List what could be a different number, size or shape here:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Number of $x$ variables in the chain: here 3, smallest that makes sense is 2. Try 2, then 3. I can't think of anything else, they're all binary.

**Coach:** Logged. Since everything is binary, the instance is just a list of $0/1$ patterns. Is there anything about those patterns you could count or sort?

**Student:** Which patterns are "good" ($y$ must be 1) and which are bad. For 3 variables there are 8 patterns. I'll add a row "good patterns".

**Coach:** Good. Read "if and only if" again: how many separate things does it ask the constraints to do?

**Student:** Two: if the chain holds, force $y=1$; if it fails, force $y=0$. So one row for each direction.

**Coach:** That table is ready. Start with $n=2$: $y=1$ iff $x_1\le x_2$. List the 4 patterns, mark the good ones, then find an inequality that pushes $y$ down to 0 on the bad pattern.

**Student:** $00$, $01$, $11$ are good; $10$ is bad. For $10$ I want $y\le0$, and $y\le1$ elsewhere: $y\le1-x_1+x_2$ gives $0$ at $10$ and at least 1 otherwise. For the other direction, $y\ge1-x_1+x_2$ gives $1, 2, 1$ on the good ones and $0$ on $10$. So both together.

**Coach:** Checked on all four patterns: the upper bound is 0 only at $10$, the lower bound is at least 1 exactly on $00$, $01$, $11$. Log:

| Case | Result | Notes |
|---|---|---|
| $n=2$ | $y\le1-x_1+x_2$, $y\ge1-x_1+x_2$ | one inequality each way |

Now $n=3$. Before listing: how many of the 8 patterns do you expect to be good?

**Student:** I'd guess 4. Listing: $000$, $001$, $011$, $111$ good, the other 4 bad. Yes, 4. Upper side: the chain fails when $x_1>x_2$ or $x_2>x_3$, so copy the $n=2$ idea twice: $y\le1-x_1+x_2$ and $y\le1-x_2+x_3$. Lower side: copy too, $y\ge1-x_1+x_3$, since $x_1\le x_3$ follows from the chain.

**Coach:** Your prediction of 4 is right, and both upper bounds check out on all 8 patterns. Check your lower bound on the pattern $010$: what does it force?

**Student:** $1-0+0=1$, so $y\ge1$. But $010$ is bad, and my upper bound says $y\le1-1+0=0$. So there's no feasible $y$ at all. That's wrong: the model must allow $010$ with $y=0$. My slip, $x_1\le x_3$ doesn't mean the chain holds.

**Coach:** Logged the trap: $y\ge1-x_1+x_3$ fires at $010$ (and at $101$). Before fixing it, look at your four good patterns. Can you group them into two families, each of which one inequality could cover?

**Student:** $000$ and $001$ both have $x_1=x_2=0$; $011$ and $111$ both have $x_2=x_3=1$. So $y\ge1-x_1-x_2$ is 1 only when $x_1=x_2=0$, and $y\ge x_2+x_3-1$ is 1 only when $x_2=x_3=1$. I predict these are 1 on exactly the good patterns and $\le0$ on the bad ones.

**Coach:** Checked on all 8 patterns: the larger of the two lower bounds is 1 exactly on $000$, $001$, $011$, $111$ and 0 on the other four, matching the upper bounds, so $y$ is forced in every case. Prediction confirmed. Climb: which step of your $n=2$ work relied on the small size?

**Student:** At $n=2$ there are 3 good patterns and they all happened to fit under one linear inequality. At $n=3$ the good patterns don't fit under one, so the "copy the $n=2$ inequality" step broke.

**Coach:** Write the full model and why it works, in one to three sentences.

**Student:** $y\le1-x_1+x_2$ and $y\le1-x_2+x_3$ force $y=0$ whenever one link of the chain fails. $y\ge1-x_1-x_2$ forces $y=1$ on $000$, $001$, and $y\ge x_2+x_3-1$ forces $y=1$ on $011$, $111$, which are all the good patterns. With $x,y$ binary that's exactly $y=1$ iff $x_1\le x_2\le x_3$.

**Coach:** That matches every row of your log. One-sentence lesson?

**Student:** For an "iff" on binaries, list the patterns, write each direction separately, and check every pattern because one lower inequality might not cover them all.

**Coach:** **Small cases:** $n=2$ (one inequality each way); $n=3$ (4 good patterns; $y\ge1-x_1+x_3$ breaks at $010$).
**The step that used the small value:** "At $n=2$ there are 3 good patterns and they all happened to fit under one linear inequality."
**The general argument:** "$y\le1-x_1+x_2$ and $y\le1-x_2+x_3$ force $y=0$ whenever one link fails. $y\ge1-x_1-x_2$ forces $y=1$ on $000$, $001$, and $y\ge x_2+x_3-1$ forces $y=1$ on $011$, $111$."
**Lesson:** "For an 'iff' on binaries, list the patterns, write each direction separately, and check every pattern because one lower inequality might not cover them all."
