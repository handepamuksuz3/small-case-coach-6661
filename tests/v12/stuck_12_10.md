**Student:** Ch. 12 #10: "Devise a graph with negative arcs but no negative cycles for which Dijkstra's algorithm does not find an optimal solution." I'm honestly lost. We did Dijkstra in class, but I have no idea how I'd make it fail.

**Coach:**
**Problem type:** construct a counterexample. You need one specific graph, with at least one negative arc and no negative cycle, where Dijkstra's final labels are not the true shortest distances.
**Where you are:** you know the algorithm but have no starting point. Shrinking gives you one.
**Your first task:** list everything in this problem that could be a different number, size or shape. Put each one in a row.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

*(decision: Stage 0 → Stage 1, empty table given; student already said where they're stuck)*

**Student:**

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| number of nodes | how big the graph is | 3 | 3 |

I'm not sure what else goes in there.

**Coach:** That row belongs there. Read the statement again. Which other quantities in a shortest-path problem could be changed without changing the question?

*(decision: Stage 1, P1: arc lengths and their signs missing, not named)*

**Student:** I don't know... a graph has nodes and arcs, so maybe the number of arcs? I'll add: number of arcs | which arcs exist | 2 | 2, 3.

**Coach:** Logged. What about each arc itself? Besides how many there are, is there anything about a single arc you could change?

*(decision: Stage 1, still missing arc lengths → P2: points to the area (one arc), not the parameter)*

**Student:** Its length! And the problem says negative, so whether it's positive or negative.

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|
| number of nodes | how big the graph is | 3 | 3 |
| number of arcs | which arcs exist | 2 | 2, 3 |
| arc lengths | cost of each arc | any number | small ones, at least one negative |

And "no negative cycles" is a rule I have to check, not a parameter, I think.

**Coach:** Good, keep that rule next to the table. Your smallest node count is 3. Is 3 really the smallest graph where the question still makes sense?

*(decision: Stage 1, values skip a key check (no smaller rung); ask, don't correct)*

**Student:** I guess 2 nodes, $s$ and $t$, with one arc. Ladder: 2 nodes, then 3, then 4 if I need it.

**Coach:** Your ladder, logged. **Stage 2 (SOLVE)**, smallest first. **Task:** take 2 nodes with a negative arc and run Dijkstra from $s$, step by step. Is its answer right?

*(decision: Stage 1 → Stage 2; ladder accepted, first rung)*

**Student:** One arc $s \to t$ of length $-3$. Dijkstra: $s$ permanent at $0$; $t$ gets label $-3$; $t$ permanent at $-3$. The true distance is $-3$. So it's right. I don't know if some other 2-node graph could fool it.

**Coach:** Checking your graph, and every 2-node graph with lengths $-3$ to $3$ and no negative cycle:

[CHECK]
```js
// Dijkstra as in the book: each node made permanent once, permanent labels never change
function dijkstra(n, arcs, s) {
  const d = Array(n).fill(Infinity), perm = Array(n).fill(false); d[s] = 0;
  for (let k = 0; k < n; k++) {
    let u = -1; for (let i = 0; i < n; i++) if (!perm[i] && (u < 0 || d[i] < d[u])) u = i;
    perm[u] = true;
    for (const [a, b, w] of arcs) if (a === u && !perm[b] && d[u] + w < d[b]) d[b] = d[u] + w;
  }
  return d;
}
// true distances (Bellman-Ford), fine because there is no negative cycle
function trueDist(n, arcs, s) {
  const d = Array(n).fill(Infinity); d[s] = 0;
  for (let k = 0; k < n - 1; k++) for (const [a, b, w] of arcs) if (d[a] + w < d[b]) d[b] = d[a] + w;
  return d;
}
// your graph: s = 0, t = 1, arc s->t of length -3
console.log("your graph: Dijkstra", dijkstra(2, [[0, 1, -3]], 0).join(","), " true", trueDist(2, [[0, 1, -3]], 0).join(","));
// every 2-node graph: arc s->t alone, or arcs both ways; lengths -3..3; no negative cycle
let wrong = 0, tried = 0;
for (let w1 = -3; w1 <= 3; w1++) for (const w2 of [null, -3, -2, -1, 0, 1, 2, 3]) {
  if (w2 !== null && w1 + w2 < 0) continue;              // skip negative cycles
  const arcs = w2 === null ? [[0, 1, w1]] : [[0, 1, w1], [1, 0, w2]];
  tried++; if (dijkstra(2, arcs, 0).join() !== trueDist(2, arcs, 0).join()) wrong++;
}
console.log("2-node graphs tried:", tried, " Dijkstra wrong on:", wrong);
```
→ output:
```
your graph: Dijkstra 0,-3  true 0,-3
2-node graphs tried: 35  Dijkstra wrong on: 0
```
[/CHECK]

| Case | Result | Notes |
|---|---|---|
| 2 nodes, $s\to t = -3$ | Dijkstra $-3$, true $-3$ | right |
| all 2-node graphs, lengths $-3..3$ | never wrong | 2 nodes is too small to fool it |

Next rung: 3 nodes. **Predict first:** can it be fooled with 3? Then try one graph.

*(decision: T6 → log updated, prediction for next rung)*

**Student:** I don't know, maybe? I'd guess you need a lot of nodes. I tried $s \to a = -1$, $a \to b = -1$, $s \to b = 5$. Dijkstra: $s$ at $0$; $a = -1$, $b = 5$; $a$ is smallest, permanent at $-1$; then $a \to b$ gives $-2 < 5$, so $b = -2$; $b$ permanent at $-2$. True distance to $b$ is also $-2$. It's right again.

**Coach:** Your run is correct:

[CHECK]
```js
// Dijkstra as in the book: each node made permanent once, permanent labels never change
function dijkstra(n, arcs, s) {
  const d = Array(n).fill(Infinity), perm = Array(n).fill(false); d[s] = 0;
  for (let k = 0; k < n; k++) {
    let u = -1; for (let i = 0; i < n; i++) if (!perm[i] && (u < 0 || d[i] < d[u])) u = i;
    perm[u] = true;
    for (const [a, b, w] of arcs) if (a === u && !perm[b] && d[u] + w < d[b]) d[b] = d[u] + w;
  }
  return d;
}
// true distances (Bellman-Ford), fine because there is no negative cycle
function trueDist(n, arcs, s) {
  const d = Array(n).fill(Infinity); d[s] = 0;
  for (let k = 0; k < n - 1; k++) for (const [a, b, w] of arcs) if (d[a] + w < d[b]) d[b] = d[a] + w;
  return d;
}
// your graph: s = 0, a = 1, b = 2;  s->a -1,  a->b -1,  s->b 5
const g = [[0, 1, -1], [1, 2, -1], [0, 2, 5]];
console.log("Dijkstra (s,a,b):", dijkstra(3, g, 0).join(", "), "  true:", trueDist(3, g, 0).join(", "));
```
→ output:
```
Dijkstra (s,a,b): 0, -1, -2   true: 0, -1, -2
```
[/CHECK]

| Case | Result | Notes |
|---|---|---|
| 3 nodes: $s\to a=-1$, $a\to b=-1$, $s\to b=5$ | Dijkstra right | both negative arcs on the path out of $s$ |

So you put two negative arcs in a row, plus a long direct arc, and Dijkstra still got it right. What did you expect would make it go wrong?

*(decision: T6 (rung correct, no counterexample yet) → H0: restate their attempt, ask what they expected)*

**Student:** I don't know. I thought the negative numbers would just confuse it somehow, make it pick wrong. But it didn't.

**Coach:** This asks you to construct a counterexample. Set aside how to build it for a moment: at the end of the run, what would Dijkstra's output have to look like for it to count as wrong?

*(decision: T1 → up one level, H1: asks about the kind of answer)*

**Student:** Some node's final label would have to be bigger than its true shortest distance. Okay. But I don't know how to make that happen.

**Coach:** Look at your own table and your log. Which row of your table have you varied least so far?

*(decision: T1 → up one level, H2: sends them back to their own table)*

**Student:** Arc lengths, I think. I always put the negatives right at the start, out of $s$. Let me move it: $s \to a = 2$, $a \to b = -1$, $s \to b = 3$. Dijkstra: $s$ at $0$; $a = 2$, $b = 3$. $a$ is smallest, permanent at $2$. Then $b$ permanent at $3$. But the true distance to $b$ is $s \to a \to b = 2 - 1 = 1$. Dijkstra says $3$, true is $1$. I think I broke it!

**Coach:** Before that goes in the log, run again the step right after $a$ becomes permanent.

*(decision: T3 (wrong Dijkstra run) → point to where, not what; not corrected)*

**Student:** When $a$ becomes permanent, Dijkstra looks at the arcs out of $a$: $a \to b$ is $-1$, so $2 - 1 = 1 < 3$, and $b$ isn't permanent yet, so $b$ becomes $1$. Then $b$ is permanent at $1$. So it's right again. Sorry, I skipped that update. I really don't know what else to try.

**Coach:** Your corrected run checks out:

[CHECK]
```js
// Dijkstra as in the book: each node made permanent once, permanent labels never change
function dijkstra(n, arcs, s) {
  const d = Array(n).fill(Infinity), perm = Array(n).fill(false); d[s] = 0;
  for (let k = 0; k < n; k++) {
    let u = -1; for (let i = 0; i < n; i++) if (!perm[i] && (u < 0 || d[i] < d[u])) u = i;
    perm[u] = true;
    for (const [a, b, w] of arcs) if (a === u && !perm[b] && d[u] + w < d[b]) d[b] = d[u] + w;
  }
  return d;
}
// true distances (Bellman-Ford), fine because there is no negative cycle
function trueDist(n, arcs, s) {
  const d = Array(n).fill(Infinity); d[s] = 0;
  for (let k = 0; k < n - 1; k++) for (const [a, b, w] of arcs) if (d[a] + w < d[b]) d[b] = d[a] + w;
  return d;
}
// your graph: s = 0, a = 1, b = 2;  s->a 2,  a->b -1,  s->b 3
const g = [[0, 1, 2], [1, 2, -1], [0, 2, 3]];
console.log("Dijkstra (s,a,b):", dijkstra(3, g, 0).join(", "), "  true:", trueDist(3, g, 0).join(", "));
```
→ output:
```
Dijkstra (s,a,b): 0, 2, 1   true: 0, 2, 1
```
[/CHECK]

| Case | Result | Notes |
|---|---|---|
| 3 nodes: $s\to a=2$, $a\to b=-1$, $s\to b=3$ | Dijkstra right | first run skipped the update from $a$; $b$ was still temporary |

When Dijkstra makes a node permanent, what is it assuming about all the paths it hasn't looked at yet?

*(decision: progress at H2, then T1 again ("don't know what else to try") → up one level, H3: points toward permanence without naming a case)*

**Student:** That... it's finished with that node? I don't really know what it assumes. It just takes the smallest label each time.

**Coach:** Try this rung: 3 nodes, every arc out of $s$ positive, and exactly one arc between the other two nodes, which is negative. Try a few.

*(decision: T1 → up one level, H4: names one specific family of cases, no values or directions)*

**Student:** $s\to a = 2$, $s \to b = 3$, $a \to b = -1$: that's my last one, right. $s \to a = 1$, $s \to b = 4$, $a \to b = -2$: $a$ permanent at $1$, then $b = \min(4, -1) = -1$, permanent. Right. $s \to a = 3$, $s \to b = 3$, $a \to b = -5$: tie, I took $a$ first, then $b = -2$. Right. It's always right. Maybe Dijkstra just works on 3 nodes?

**Coach:** All three runs check out:

[CHECK]
```js
// Dijkstra as in the book: each node made permanent once, permanent labels never change
function dijkstra(n, arcs, s) {
  const d = Array(n).fill(Infinity), perm = Array(n).fill(false); d[s] = 0;
  for (let k = 0; k < n; k++) {
    let u = -1; for (let i = 0; i < n; i++) if (!perm[i] && (u < 0 || d[i] < d[u])) u = i;
    perm[u] = true;
    for (const [a, b, w] of arcs) if (a === u && !perm[b] && d[u] + w < d[b]) d[b] = d[u] + w;
  }
  return d;
}
// true distances (Bellman-Ford), fine because there is no negative cycle
function trueDist(n, arcs, s) {
  const d = Array(n).fill(Infinity); d[s] = 0;
  for (let k = 0; k < n - 1; k++) for (const [a, b, w] of arcs) if (d[a] + w < d[b]) d[b] = d[a] + w;
  return d;
}
// your graphs: s = 0, a = 1, b = 2; arcs out of s positive, one negative arc a->b
const graphs = {
  "s->a 2, s->b 3, a->b -1": [[0, 1, 2], [0, 2, 3], [1, 2, -1]],
  "s->a 1, s->b 4, a->b -2": [[0, 1, 1], [0, 2, 4], [1, 2, -2]],
  "s->a 3, s->b 3, a->b -5": [[0, 1, 3], [0, 2, 3], [1, 2, -5]],
};
for (const [name, g] of Object.entries(graphs))
  console.log(name, "  Dijkstra:", dijkstra(3, g, 0).join(", "), "  true:", trueDist(3, g, 0).join(", "));
```
→ output:
```
s->a 2, s->b 3, a->b -1   Dijkstra: 0, 2, 1   true: 0, 2, 1
s->a 1, s->b 4, a->b -2   Dijkstra: 0, 1, -1   true: 0, 1, -1
s->a 3, s->b 3, a->b -5   Dijkstra: 0, 3, -2   true: 0, 3, -2
```
[/CHECK]

| Case | Result | Notes |
|---|---|---|
| 3 nodes, $s\to a=1$, $s\to b=4$, $a\to b=-2$ | right | |
| 3 nodes, $s\to a=3$, $s\to b=3$, $a\to b=-5$ | right | tie |

"Always right on 3 nodes" rests on graphs that share one feature. In every one of them, $a$ was made permanent first. Which way did the negative arc point, compared with $a$?

*(decision: T4 (general claim from one kind of graph) + T1 → up one level, H5: one feature inside their own rung)*

**Student:** From $a$ to $b$. Out of $a$, into $b$. And $b$ was still temporary, so Dijkstra updated it. I don't see what else it could do. I'm sorry, I'm stuck.

**Coach:** Here is a different example of the same idea, not a graph. A race judge uses this rule: "whoever has the smallest total time so far gets their result declared final, and it is never changed."
- Ana has finished the whole race: total $4$.
- Ben has run part of it: $6$ so far, one stage left.
- The rule: $4$ is the smallest, so Ana's $4$ is declared final, and Ana wins.

If every stage adds time $\ge 0$, that's safe: Ben ends at $6$ or more. But suppose Ben's last stage is a time bonus of $-3$. Ben finishes at $6 - 3 = 3 < 4$, and the "final" result was wrong. What broke the rule: something was declared final, and *afterwards* a negative step let someone who looked worse at that moment come in under it.

Now look for the same thing in your own 3-node graphs.

*(decision: T1 → up one level, H6: parallel example worked through (not their case, not a graph), then handed back)*

**Student:** Oh. In Dijkstra, "declared final" is "permanent". In the race, the bonus came *after* Ana was declared final. In all my graphs, the negative arc went into $b$ while $b$ was still temporary, so Dijkstra could fix it. I need the negative arc to come after a node is permanent, and it has to change *that* node's label, so it has to point *into* $a$. From $b$. Try: $s \to a = 2$, $s \to b = 3$, $b \to a = -2$. Dijkstra: $s$ at $0$; $a = 2$, $b = 3$; $a$ permanent at $2$ since $2 < 3$. Then $b$ permanent at $3$; $b \to a$ would give $1$, but $a$ is already permanent, so it stays $2$. True distance to $a$: $s \to b \to a = 3 - 2 = 1$. Dijkstra is wrong! And there's no cycle at all, so no negative cycle.

**Coach:** Checked, including the negative-cycle rule:

[CHECK]
```js
// Dijkstra as in the book: each node made permanent once, permanent labels never change
function dijkstra(n, arcs, s) {
  const d = Array(n).fill(Infinity), perm = Array(n).fill(false); d[s] = 0;
  for (let k = 0; k < n; k++) {
    let u = -1; for (let i = 0; i < n; i++) if (!perm[i] && (u < 0 || d[i] < d[u])) u = i;
    perm[u] = true;
    for (const [a, b, w] of arcs) if (a === u && !perm[b] && d[u] + w < d[b]) d[b] = d[u] + w;
  }
  return d;
}
// true distances (Bellman-Ford), fine because there is no negative cycle
function trueDist(n, arcs, s) {
  const d = Array(n).fill(Infinity); d[s] = 0;
  for (let k = 0; k < n - 1; k++) for (const [a, b, w] of arcs) if (d[a] + w < d[b]) d[b] = d[a] + w;
  return d;
}
// your graph: s = 0, a = 1, b = 2;  s->a 2,  s->b 3,  b->a -2
const g = [[0, 1, 2], [0, 2, 3], [2, 1, -2]];
console.log("Dijkstra (s,a,b):", dijkstra(3, g, 0).join(", "), "  true:", trueDist(3, g, 0).join(", "));
// negative-cycle test: one more round of Bellman-Ford must change nothing
const d = trueDist(3, g, 0);
console.log("negative cycle?", g.some(([a, b, w]) => d[a] + w < d[b]) ? "yes" : "no");
```
→ output:
```
Dijkstra (s,a,b): 0, 2, 3   true: 0, 1, 3
negative cycle? no
```
[/CHECK]

| Case | Result | Notes |
|---|---|---|
| 3 nodes: $s\to a=2$, $s\to b=3$, $b\to a=-2$ | Dijkstra $a=2$, true $a=1$ | **counterexample**; no cycle, so no negative cycle |

**Stage 4 (CLIMB).** Which step of your run went wrong, and which of your specific numbers made it go wrong?

*(decision: T6 (counterexample correct) → step back down; Stage 4, climb question 1)*

**Student:** The step where $a$ was made permanent at $2$. It picked $a$ because $2 < 3$. Making it permanent assumed no path found later could be shorter. With all arcs $\ge 0$ that's true: any path through $b$ already costs at least $3$, and adding more can only make it bigger, so it could never beat $2$. My $-2$ on $b \to a$ is what made a later path shorter.

**Coach:** That's the step, in your words. For a general graph, what has to be true about the arcs for "permanent" to be safe? Check your answer against every row of your log, including the 3-node graphs that didn't break. Then write your one-line lesson.

*(decision: Stage 4, climb questions 2 and 3 + lesson)*

**Student:** For "permanent" to be safe, every path found later has to cost at least as much as the label it's compared with, which holds if all arcs are $\ge 0$. My log: the 2-node graphs, nothing can come back into $t$ after it's permanent ✓. My other 3-node graphs: the negative arc always went into $b$ while $b$ was still temporary, so Dijkstra could still lower it ✓. The last one: the negative arc went into $a$ after $a$ was permanent ✗, and that's the only one that broke. Lesson: "Dijkstra breaks when a negative arc reaches a node after that node is already permanent; with no negative arcs, a path found later can never be cheaper."

**Coach:**
**What the small cases showed:** 2 nodes can't fool Dijkstra. On 3 nodes, a negative arc into a node that is still temporary just gets used. Your graph $s\to a=2$, $s\to b=3$, $b\to a=-2$ fools it, with no cycle at all.
**The step that needed generalizing:** your own words: making $a$ permanent "assumed no path found later could be shorter."
**Trap to remember:** putting the negative arc where Dijkstra can still use it; also skipping the update step when you run it by hand.
**One-line lesson (in your words):** "Dijkstra breaks when a negative arc reaches a node after that node is already permanent; with no negative arcs, a path found later can never be cheaper."

*(decision: Stage 4 closed: climb question answered in student's words → closing template)*
