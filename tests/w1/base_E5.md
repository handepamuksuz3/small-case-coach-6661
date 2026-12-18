**Student:** For a DAG with nodes $s$ and $t$, I need a fast algorithm for the number of $s$–$t$ paths. I don't really know where to start. Do I list all the paths?

**Coach:** Listing all paths would work but can be very slow, because the number of paths can grow exponentially with the size of the graph. For example, a chain of $k$ "diamonds" (each diamond gives two choices) has $2^k$ paths.

The standard approach is dynamic programming. Define $N(v)$ = the number of paths from $s$ to $v$. Can you think of how $N(v)$ relates to the values at other nodes?

**Student:** Every path to $v$ has to come through some edge. So maybe $N(v)$ is the sum of $N(w)$ over the edges $(v,w)$ leaving $v$?

**Coach:** Close, but the direction is flipped. A path from $s$ to $v$ ends with an edge coming **into** $v$, say $(u,v)$. Before that edge, it's a path from $s$ to $u$. So:

$$N(v)=\sum_{(u,v)\in E} N(u),\qquad N(s)=1.$$

The sum over edges leaving $v$ would count paths starting at $v$, which is a different quantity (that version is also valid if you define $M(v)$ = number of paths from $v$ to $t$, with $M(t)=1$).

**Student:** Oh, right, I mixed up in and out. But how do I know $N(u)$ is already computed when I need it?

**Coach:** That's where the DAG property matters. A DAG has a topological order: an ordering of nodes where every edge goes from an earlier node to a later one. If you process nodes in that order, all predecessors $u$ of $v$ come before $v$, so $N(u)$ is ready.

The algorithm:
1. Compute a topological order (for example with Kahn's algorithm or DFS), time $O(|V|+|E|)$.
2. Set $N(v)=0$ for all $v$, then $N(s)=1$.
3. For each node $u$ in topological order, for each edge $(u,v)$, add $N(u)$ to $N(v)$.
4. Output $N(t)$.

Each edge is handled once, so the total time is $O(|V|+|E|)$.

**Student:** What about nodes that come before $s$ in the order?

**Coach:** They have $N=0$ since no path from $s$ reaches them (all edges go forward in the order, so nothing after $s$ can lead back). Adding $0$ does nothing, so they're harmless. You can also just start the loop at $s$.

**Student:** Let me try a small example. Edges $s\to a$, $s\to b$, $a\to b$, $a\to t$, $b\to t$. Order $s,a,b,t$. $N(s)=1$, $N(a)=1$, $N(b)=N(s)+N(a)=2$, $N(t)=N(a)+N(b)=3$.

**Coach:** That's correct. Checking by listing: $s\,a\,t$, $s\,b\,t$, $s\,a\,b\,t$, which is three paths, matching $N(t)=3$.

**Student:** Why does this need a DAG? Couldn't I do it on any graph?

**Coach:** With a directed cycle reachable from $s$ and leading to $t$, you could go around the cycle any number of times, so the number of walks would be infinite, and there's no topological order to process nodes in. Counting simple paths in a general graph is a much harder problem (it's #P-complete). The acyclicity is what makes the linear-time DP possible.

**Student:** Okay, so my answer: topological sort, then $N(v)=\sum_{(u,v)}N(u)$ with $N(s)=1$, total $O(|V|+|E|)$.

**Coach:** Exactly. For a full answer, include a short correctness argument: by induction along the topological order, $N(v)$ equals the number of $s$–$v$ paths, because each such path is uniquely split into an $s$–$u$ path plus the last edge $(u,v)$. One practical note: the counts can be exponentially large, so if your course cares about bit complexity, mention that the numbers have $O(|V|)$ bits.
