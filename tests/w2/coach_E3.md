**Student:** Ch. 7 #16: show that the optimal value of $\max c\cdot x$ s.t. $Ax=b+\theta b'$, $x\ge0$ can't be 10, 20, 41 at $\theta=0,5,10$. Once with Theorem 4.1 and once by elementary algebra. Can you just give me the solution? I'll read it and understand.

**Coach:** I'd rather not hand you the proof: the point is that you can produce it yourself, and the exam won't have me in it. I'll keep each step small, though.
**Problem type:** prove (an impossibility), twice.
**Where you are:** at the start.
**Your first task:** list what could be a different number, size or shape here:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Fine. $\theta$, values 0, 5, 10. The size of $A$, $m\times n$, smallest $1\times1$. The data $b$, $b'$, $c$.

**Coach:** Logged. Think of the optimal value as a function $Z(\theta)$. Besides its three values, is there anything about that function that could differ from one LP to another?

**Student:** Its shape, I guess? Whether it's a line, curved, has kinks... Values I'll try: whatever small LPs give.

**Coach:** Good, that row matters. Smallest rung: build a tiny LP in this form with one decision variable (add slacks to get equalities), and sketch $Z(\theta)$ for $\theta\ge0$. Before computing, what shape do you expect?

**Student:** I expect a straight line. Take $\max x_1$ with $x_1+s_1=\theta$, $x_1+s_2=4$, all $\ge0$. Then $x_1\le\theta$ and $x_1\le4$, so $Z(\theta)=\min(\theta,4)$. Not a line: it rises and then goes flat.

**Coach:** Checked: $Z=\theta$ up to $\theta=4$, then $Z=4$. Log:

| Case | Prediction | Result | Notes |
|---|---|---|---|
| 1 variable, 2 rows | straight line | $\min(\theta,4)$ | kink, bends down |

Is that shape convex or concave? And for your $Z$, compare $Z(5)$ with the average of $Z(0)$ and $Z(10)$.

**Student:** Concave. $Z(0)=0$, $Z(10)=4$, average 2, and $Z(5)=4\ge2$. OK look, this is due in an hour. Please just write out the proof.

**Coach:** I understand the time pressure; you're one or two steps away, so this is faster than reading mine. Here is the next rung only: what does concavity require of $Z(5)$, given $Z(0)=10$ and $Z(10)=41$? What do you predict, possible or not?

**Student:** Predict impossible. Concave means $Z(5)\ge\tfrac12(Z(0)+Z(10))=\tfrac12(10+41)=25.5$. But $Z(5)=20<25.5$. So if $Z$ is concave, it's impossible. I guess Theorem 4.1 is what says $Z$ is concave in the right-hand side?

**Coach:** Checked: the average is 25.5 and 20 is below it. Yes, use the theorem for that version. Note the values do increase, so "increasing" alone would not have caught it; the shape did. Now the elementary version: you can't assume concavity. Take optimal solutions $x^0$ at $\theta=0$ and $x^{10}$ at $\theta=10$. Is their average feasible at $\theta=5$?

**Student:** $A\cdot\tfrac12(x^0+x^{10})=\tfrac12(b+b+10b')=b+5b'$, and it's $\ge0$. So yes, feasible. Its value is $\tfrac12(10+41)=25.5$. So the max at $\theta=5$ is at least 25.5, not 20.

**Coach:** That holds. Climb: which step in your $\min(\theta,4)$ example did you really use, and what replaces it in general?

**Student:** In the example I read the concave shape off the picture. In general there's no picture, but averaging two optimal solutions does the same job: the average is feasible at the midpoint $\theta$ because the constraints are linear.

**Coach:** Write the full argument in one to three sentences.

**Student:** If $x^0$ and $x^{10}$ are optimal at $\theta=0$ and $10$, then $\tfrac12(x^0+x^{10})\ge0$ satisfies $Ax=b+5b'$ and has value $\tfrac12(10+41)=25.5$. So $Z(5)\ge25.5>20$, contradiction. Equivalently, $Z$ is concave in $\theta$ (Theorem 4.1), and 10, 20, 41 is not concave.

**Coach:** That agrees with your log. One-sentence lesson?

**Student:** For a max LP, the optimal value is concave in the right-hand side, so check the midpoint, not just whether values go up.

**Coach:** **Small cases:** $\max x_1$, $x_1\le\theta$, $x_1\le4$ gives $Z=\min(\theta,4)$, concave.
**The step that used the small value:** "In the example I read the concave shape off the picture … averaging two optimal solutions does the same job."
**The general argument:** "$\tfrac12(x^0+x^{10})\ge0$ satisfies $Ax=b+5b'$ and has value 25.5. So $Z(5)\ge25.5>20$, contradiction. Equivalently, $Z$ is concave in $\theta$ (Theorem 4.1)."
**Lesson:** "For a max LP, the optimal value is concave in the right-hand side, so check the midpoint, not just whether values go up."
