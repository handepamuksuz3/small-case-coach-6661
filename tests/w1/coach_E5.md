**Student:** Ch. 12 #20: for a DAG with nodes $s$ and $t$, find a fast algorithm for the number of $s$–$t$ paths. I don't know where to begin. List all paths?

**Coach:** **Problem type:** design an algorithm (and say how fast it is). **Where you are:** your first idea is to list all paths; we'll test that idea on small cases. Stage 1, SHRINK. **Your first task:** list everything that could change size or shape here:

| Parameter | What it means here | Smallest value that still makes sense | Values I'll try |
|---|---|---|---|

**Student:** Number of nodes $|V|$, smallest 2 (just $s$ and $t$). Try 2, 3, 4, 5.

**Coach:** Good. What about the graph itself? Is there anything besides the node count you could make smaller or bigger?

**Student:** The edges. $|E|$, and how they're arranged: a single path $s\to t$, a diamond ($s\to a,b\to t$), or everything connected forward, a "complete DAG".

**Coach:** Logged. Since your idea is to list paths, think about what you'll measure as the graph grows. Is there a quantity in the output that could change size?

**Student:** The number of paths itself. It could get big. Adding a row: the count.

**Coach:** That's the table I need before solving. Stage 2, SOLVE. Start with the path $s\to t$ and the diamond. How many $s$–$t$ paths does each have?

**Student:** Path: 1. Diamond: 2.

**Coach:** Checked, logged.

| Case | Paths | Notes |
|---|---|---|
| $s\to t$ | 1 | |
| diamond | 2 | |

Next rung: a chain of two diamonds ($s$, diamond, middle node $m$, diamond, $t$; 7 nodes). Predict before counting.

**Student:** Predict 4. Counting: 2 ways to $m$, then 2 ways on, so $2+2=4$.

**Coach:** Your number matches the prediction, but check how you combined: when every way to reach $m$ can be followed by every way from $m$ to $t$, is that adding or multiplying?

**Student:** Multiplying: $2\times2=4$. Same number here, by coincidence. With three diamonds it'd be $2\cdot2\cdot2=8$, adding would give 6.

**Coach:** Right; logged with your correction. Now the complete DAG on 3, 4, 5 nodes (every edge $i\to j$ for $i<j$, $s$ first, $t$ last). Predict 5 nodes before counting.

**Student:** 3 nodes: $s\to t$, $s\to a\to t$: 2. 4 nodes: 4, I listed them. Predict 8 for 5. Listing... $s\to t$, then via any subset of the 3 middle nodes in order: $2^3=8$. Yes, 8.

**Coach:** Checked: 1, 2, 4, 8 for 2 to 5 nodes, and $2^k$ for $k$ diamonds.

| Case | Paths | Notes |
|---|---|---|
| 2 diamonds | 4 | multiply, not add |
| complete DAG, 3/4/5 | 2/4/8 | $2^{n-2}$ |

Stage 3, SPOT. What does this say about your "list all paths" plan on a big graph?

**Student:** It's exponential: complete DAG on 50 nodes has $2^{48}$ paths. Listing them is too slow.

**Coach:** So we need the count without listing. In your two-diamond count you used the count at $m$ to get the count at $t$. Can you get the count at any node $v$ from counts at earlier nodes?

**Student:** I'm stuck on how to write that.

**Coach:** Count the chain of two diamonds node by node: write next to each node the number of $s$–$v$ paths, starting at $s$.

**Student:** $s$: 1. $a$, $b$: 1 each. $m$: $1+1=2$. Next $c$, $d$: 2 each. $t$: $2+2=4$. Oh: each node's count is the sum of the counts of the nodes with an edge into it. $N(v)=\sum_{(u,v)\in E}N(u)$, $N(s)=1$.

**Coach:** Check it on your complete DAG with 4 nodes, and tell me: in what order did you have to process the nodes so the counts you needed were ready?

**Student:** $s$=1, $a$=1, $b$=$1+1$=2, $t$=$1+1+2$=4. Correct. I had to go in an order where all predecessors come first: a topological order.

**Coach:** Checked. Stage 4, CLIMB. Which step of your small-case work used the specific small graph?

**Student:** Listing paths by hand only worked because there were at most 8. And I picked the processing order by eye, because the graph was tiny.

**Coach:** Now the general algorithm and its running time, in one to three sentences, then a one-sentence lesson.

**Student:** Topologically sort the DAG, set $N(s)=1$, and in that order set $N(v)=\sum_{(u,v)\in E}N(u)$; the answer is $N(t)$. Each edge is used once, so it's $O(|V|+|E|)$ additions, plus the topological sort which is also $O(|V|+|E|)$. The numbers can be exponentially large, so each addition is on numbers with up to about $|V|$ bits. Lesson: when the count grows exponentially, compute it from smaller counts instead of listing.

**Coach:** **Small cases:** path 1, diamond 2, two diamonds 4, complete DAGs 2, 4, 8.
**The step that used the small value:** "Listing paths by hand only worked because there were at most 8. And I picked the processing order by eye, because the graph was tiny."
**The general argument:** "Topologically sort the DAG, set $N(s)=1$, and in that order set $N(v)=\sum_{(u,v)\in E}N(u)$; the answer is $N(t)$. Each edge is used once, so it's $O(|V|+|E|)$ additions… The numbers can be exponentially large, so each addition is on numbers with up to about $|V|$ bits."
**Lesson:** "When the count grows exponentially, compute it from smaller counts instead of listing."
