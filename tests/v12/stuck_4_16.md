**Student:** Ch. 4 #16: "Sally says she has two constraints on $\mathbb{R}^3$ such that the resulting polyhedron is not unbounded. Could she be telling the truth?" I'm sorry, I don't really know where to start. My gut says no, but I couldn't tell you why.

**Coach:**
**Problem type:** prove or disprove. In plain words: can two linear inequalities in 3D give a set that is *not* unbounded?
**Where you are:** a gut feeling of "no", no argument yet. That's a fine place to start shrinking from.
**Your first task:** list everything in this problem that could be a different number, size or shape. Put each one in a row.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

*(decision: Stage 0 → Stage 1, empty table given; student already said where they're stuck)*

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| dimension $n$ | the space, $\mathbb{R}^3$ | 3 | 3 |

That's all I can find.

**Coach:** That row belongs there. Read the statement again. Which other quantities are written as numbers, or could be changed without changing the question?

*(decision: Stage 1, P1: number of constraints missing, not named)*

**Student:** I don't know... the 3 is the only number I see that I could change. The rest is about Sally.

**Coach:** What about Sally's constraints themselves? Is there anything about them you could make smaller?

*(decision: T1 in Stage 1 → P2: points to the area (her constraints), not the parameter)*

**Student:** Oh, there are two of them. So the number of constraints.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| dimension $n$ | the space, $\mathbb{R}^3$ | 3 | 3 |
| number of constraints $m$ | Sally's inequalities | 2 | 2 |

**Coach:** Both rows are right. Right now your ladder has one rung, $n=3$, $m=2$, which is the problem itself. For each row, what is the smallest value that still makes sense?

*(decision: Stage 1, values skip key checks (no smaller rungs); ask, don't correct)*

**Student:** Smallest... $n = 1$, a line, I guess? And $m = 1$. I'm not sure how a line will help, but I'll try: $n = 1, 2, 3$ and $m = 1, 2$.

**Coach:** Your ladder, logged. **Stage 2 (SOLVE)**, smallest first. **Task:** on a line ($n=1$), write one inequality, sketch the set it gives, and say whether it is bounded.

*(decision: Stage 1 → Stage 2; ladder accepted, first rung)*

**Student:** $x \le 4$. That's everything to the left of 4, it goes on forever, so unbounded. Then I did $m=2$ too: $x \le 4$ and $x \le 6$. That's still everything left of 4, so also unbounded. So I think two constraints are never enough, even on a line?

**Coach:** Both of your sets are right. But "never enough" is a claim about *every* pair, and you've tried one pair. **Predict first:** is there any pair of inequalities on a line that gives something other than a half-line? Then write down two or three different pairs and see.

*(decision: T4 (general claim from one pair) → ask for a prediction, then check)*

**Student:** I predicted no. But then I tried $x \ge 1$ and $x \le 4$, and that's the interval $[1, 4]$. That's bounded! So my prediction was wrong: on a line, two constraints *can* be enough. ($x \ge 1$, $x \ge 2$ is a half-line again.)

**Coach:** Right, and a useful surprise.

| Case | Result | Notes |
|---|---|---|
| $n=1$, $m=1$: $x \le 4$ | half-line, unbounded | |
| $n=1$, $m=2$: $x \le 4$, $x \le 6$ | half-line, unbounded | both point the same way |
| $n=1$, $m=2$: $x \ge 1$, $x \le 4$ | $[1,4]$, bounded | prediction was "no"; it was wrong |

Next rung, $n=2$. **Predict before you draw:** can two constraints in the plane give a bounded set? Then try $m=1$ and $m=2$.

*(decision: T6 → log updated, prediction for next rung)*

**Student:** I predict yes, like on the line. $m=1$: $x_1 \le 4$ is a half-plane, unbounded. $m=2$: $x_1 \le 4$ and $x_2 \le 4$. That's a square with corners $(0,0)$ and $(4,4)$, so bounded. So in 2D two is enough too.

**Coach:** Before that goes in the log: test your $m=2$ set at a point far down and to the left of the corner $(4,4)$.

*(decision: T3 (wrong set) → point to where, not what; not corrected)*

**Student:** Like $(-100, -100)$? $-100 \le 4$ and $-100 \le 4$. Both true, so it's in the set. Oh. I was picturing $x \ge 0$, but nobody wrote that. It's a quarter-plane, unbounded. Sorry. I also tried $x_1 \ge 1$, $x_1 \le 4$: a strip, infinite up and down. And two crossing lines make a wedge, also unbounded. Then $n=3$, $m=2$: two planes give a slab or a wedge, and they go on forever along the direction where the planes meet. So I think: on a line two can be enough, but in $\mathbb{R}^2$ and $\mathbb{R}^3$ it isn't. Sally is lying.

**Coach:** Your corrected sets check out. I tested random pairs in 2D and 3D for a direction $d \ne 0$ that neither constraint stops ($a_1^Td \le 0$ and $a_2^Td \le 0$), and your quarter-plane's walk:

[CHECK]
```js
// two random constraints a1.x <= b1, a2.x <= b2: is there a direction d != 0 with a1.d <= 0 and a2.d <= 0?
let seed = 2026;                     // fixed seed so the run is repeatable
const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const dot = (u, v) => u.reduce((s, x, i) => s + x * v[i], 0);
const cross = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
function escape(a1, a2) {
  if (a1.length === 2) {
    const det = a1[0]*a2[1] - a1[1]*a2[0];
    if (det !== 0) return [(-a2[1] + a1[1]) / det, (a2[0] - a1[0]) / det]; // solves a1.d = -1, a2.d = -1
    return a1.some(x => x !== 0) ? [-a1[1], a1[0]] : [-a2[1], a2[0]];       // parallel rows: walk along the line
  }
  const d = cross(a1, a2);                                                  // R^3: perpendicular to both normals
  if (d.some(x => x !== 0)) return d;
  const a = a1.some(x => x !== 0) ? a1 : a2;                                 // parallel rows: any d perpendicular to a
  return a[0] !== 0 || a[1] !== 0 ? [-a[1], a[0], 0] : [1, 0, 0];
}
for (const n of [2, 3]) {
  let ok = 0, tried = 0;
  for (let t = 0; t < 1000; t++) {
    const r = () => [...Array(n)].map(() => Math.round(rand() * 10 - 5));
    const a1 = r(), a2 = r();
    if (a1.every(x => x === 0) || a2.every(x => x === 0)) continue;
    tried++;
    const d = escape(a1, a2);
    if (d.some(x => x !== 0) && dot(a1, d) <= 1e-9 && dot(a2, d) <= 1e-9) ok++;
  }
  console.log(`n = ${n}, m = 2: escape direction found in ${ok} of ${tried} pairs`);
}
// your quarter-plane: x1 <= 4, x2 <= 4, walking in direction d = (-1, -1)
console.log("quarter-plane, d = (-1,-1):", dot([1, 0], [-1, -1]), dot([0, 1], [-1, -1]));
```
→ output:
```
n = 2, m = 2: escape direction found in 978 of 978 pairs
n = 3, m = 2: escape direction found in 997 of 997 pairs
quarter-plane, d = (-1,-1): -1 -1
```
[/CHECK]

| Case | Result | Notes |
|---|---|---|
| $n=2$, $m=1$ | half-plane, unbounded | |
| $n=2$, $m=2$: $x_1\le4$, $x_2\le4$ | quarter-plane, unbounded | first thought "square": an unwritten $x \ge 0$ |
| $n=2$, $m=2$: strip, wedge | unbounded | |
| $n=3$, $m=2$: slab, wedge | unbounded | |

So your answer is: Sally is lying, because every pair you tried in $\mathbb{R}^2$ and $\mathbb{R}^3$ leaves a direction to walk off in forever. What did you expect you'd need, to be sure of a "no" here?

*(decision: T6 on the rungs; T4 (the "no" covers every pair) → H0: restate their idea, ask what they expected)*

**Student:** I don't know. I guess I expected that if I tried enough pairs and they were all unbounded, that's enough? I can't think of any other shapes.

**Coach:** This is a "could she be telling the truth?" question. For "no", your claim has to hold for every possible pair. For "yes", how many pairs would you need?

*(decision: T1 → up one level, H1: asks about the kind of answer, not its content)*

**Student:** For yes, just one pair that isn't unbounded. But I haven't found one, so I'd still say no? Sorry, I'm not sure what you want me to see.

**Coach:** No need to apologize; you're doing the right work. Put your parameter table next to your log. Is there anything you chose in every log row that has no row in your table?

*(decision: T1 → up one level, H2: sends them back to their own table)*

**Student:** Hmm. In every row I picked the numbers on the right side, like the 4 and the 1. I just picked them without thinking. I'll add a row:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| right-hand sides $b$ | the numbers in the inequalities | any number | a few |

But I don't see what it changes. A different number just slides the line or plane over.

**Coach:** So far you've slid them in ways that keep the set about the same size or make it bigger. Try sliding them the other way: make the set smaller.

*(decision: T1 → up one level, H3: names a direction (shrink), not a value)*

**Student:** In $\mathbb{R}^3$ I moved the two planes of the slab closer together. It gets thinner, but it's still infinite sideways. So still unbounded. I don't know.

**Coach:** Do that same shrinking experiment on one rung: $n=1$, $m=2$, your interval $[1,4]$.

*(decision: T1 → up one level, H4: names one rung, no values)*

**Student:** $[2,3]$, then $[2.5, 2.5]$, which is just the single point $2.5$. It's bounded every time. But on the line it was already bounded, so I don't see how this helps Sally in $\mathbb{R}^3$.

**Coach:** Your two endpoints met at $2.5$. In $x \ge a$, $x \le b$, what is the set once $a$ goes past $b$, and is it bounded?

*(decision: T1 → up one level, H5: one feature of their own current case)*

**Student:** If $a > b$... like $x \ge 3$ and $x \le 2$. No number is both at least 3 and at most 2. So the set is empty. Is that even allowed? And is the empty set bounded? Bounded means it fits inside some box. There's nothing in it to stick out, so it fits in any box. So yes, bounded! And it works in $\mathbb{R}^3$ too: $x_1 \ge 3$ and $x_1 \le 2$ is empty, so it's "not unbounded". So Sally *could* be telling the truth? That feels like a trick.

**Coach:** It's allowed: a polyhedron is the solution set of finitely many linear inequalities, and nothing in that definition rules out an empty solution set. Your $\mathbb{R}^3$ pair, checked:

[CHECK]
```js
// your example in R^3:  -x1 <= -3  (that is, x1 >= 3)  and  x1 <= 2
const A = [[-1, 0, 0], [1, 0, 0]], b = [-3, 2];
const sumRow = A[0].map((a, j) => a + A[1][j]), sumRhs = b[0] + b[1];
console.log("adding the two constraints gives:", JSON.stringify(sumRow), "x <=", sumRhs);
console.log("so every point in the set would need 0 <=", sumRhs, "->", 0 <= sumRhs ? "possible" : "impossible: no point satisfies both");
```
→ output:
```
adding the two constraints gives: [0,0,0] x <= -1
so every point in the set would need 0 <= -1 -> impossible: no point satisfies both
```
[/CHECK]

| Case | Result | Notes |
|---|---|---|
| $n=1$, $m=2$: $x\ge2.5$, $x\le2.5$ | one point, bounded | |
| $n=3$, $m=2$: $x_1\ge3$, $x_1\le2$ | empty, so bounded | Sally can be telling the truth |

**Stage 4 (CLIMB).** Earlier you showed that each of your sets was unbounded. Which step of that argument depended on something about the sets you happened to pick?

*(decision: T6 (example correct) → step back down; Stage 4, climb question 1)*

**Student:** Maybe the step where I picked the numbers 4 and 1? I'm not really sure which step you mean.

**Coach:** Take one case. For the quarter-plane $x_1 \le 4$, $x_2 \le 4$, you showed it was unbounded by walking off toward $(-100,-100)$. Before you could take that walk, what did you need?

*(decision: Stage 4, climb question 1 asked once more, more concretely (not answered for them))*

**Student:** A place to start. A point that's already in the set. I walked from inside the set. In the empty set there's no point to start from, so the walk never happens. That's the step: "walk forever from a point in the set" assumed the set had a point. Every set I tried happened to have one, because I always picked the numbers so the constraints agreed.

**Coach:** That's the step, in your words. Last: go through your log row by row. Does "a point to start from, plus a direction no constraint stops" agree with every row? Then write your one-line lesson.

*(decision: Stage 4, climb question 3 (check against the log) + lesson)*

**Student:** $n=2$ and $n=3$ with $m=2$: each had a point and a direction to walk, unbounded ✓. The empty one: no point to start, bounded ✓. $n=1$, $m=2$, $[1,4]$: it has a point but it's bounded. I think that's because on a line there are only two directions, left and right, and two constraints can block both. In $\mathbb{R}^2$ and $\mathbb{R}^3$ there are more directions than two constraints can block. I'm not sure yet how to say that for general $n$. Lesson: "Before I say a set can't be bounded, I check whether it could be empty: two constraints in $\mathbb{R}^3$ can't bound a set that has a point in it, but the empty set counts as bounded."

**Coach:**
**What the small cases showed:** on a line two constraints can give a bounded interval, but every pair you tried in $\mathbb{R}^2$ and $\mathbb{R}^3$ that had a point in it left a direction to walk off in. Shrinking your own interval past a single point gave the empty set, and that is how Sally can be telling the truth.
**The step that needed generalizing:** your own words: "walk forever from a point in the set" assumed the set had a point.
**Trap to remember:** forgetting the empty set, and an unwritten $x \ge 0$ that turned a quarter-plane into a square.
**One-line lesson (in your words):** "Before I say a set can't be bounded, I check whether it could be empty: two constraints in $\mathbb{R}^3$ can't bound a set that has a point in it, but the empty set counts as bounded."
**Open task (yours):** you said you're not sure how to say "more directions than constraints can block" for general $n$. Try it for $m = 2$ in $\mathbb{R}^3$ first: can you write down one direction $d$ that neither $a_1^Tx \le b_1$ nor $a_2^Tx \le b_2$ can stop?

*(decision: Stage 4 closed: climb question answered in student's words → closing template; climb question 2 left as their open task)*
