**Student:** I have to prove that a matrix cannot have more than one saddlepoint, meaning an element that is minimal in its row and maximal in its column. I tried a few examples and I think I see it. In a $2\times 2$ matrix like $\begin{bmatrix}1&3\\2&4\end{bmatrix}$ the saddlepoint is $2$, and there is only one. In $\begin{bmatrix}5&1\\6&2\end{bmatrix}$ it's $2$, again only one. So for $2\times2$ there's always exactly one, and that should carry over to any size, right?

**Coach:** Good start testing examples! Let me check yours first. In $\begin{bmatrix}1&3\\2&4\end{bmatrix}$, the entry $2$ is the minimum of row 2 (it's smaller than $4$) and the maximum of column 1 (it's bigger than $1$), so yes, it's a saddlepoint. In $\begin{bmatrix}5&1\\6&2\end{bmatrix}$, $2$ is the minimum of row 2 and the maximum of column 2, so that's right too.

But two things to be careful about. First, a matrix doesn't always have a saddlepoint at all. For example, $\begin{bmatrix}1&0\\0&1\end{bmatrix}$: each row minimum is $0$, and neither $0$ is the largest in its column. So "always exactly one" is not true even for $2\times2$. Second, checking examples can't prove a statement for all sizes. You need a general argument.

Here is the standard argument. Suppose $a_{ij}$ and $a_{kl}$ are both saddlepoints. Look at the entry $a_{il}$ (row of the first, column of the second) and the entry $a_{kj}$. Then:

- $a_{ij}\le a_{il}$ because $a_{ij}$ is the minimum of row $i$.
- $a_{il}\le a_{kl}$ because $a_{kl}$ is the maximum of column $l$.
- $a_{kl}\le a_{kj}$ because $a_{kl}$ is the minimum of row $k$.
- $a_{kj}\le a_{ij}$ because $a_{ij}$ is the maximum of column $j$.

Chaining these gives $a_{ij}\le a_{il}\le a_{kl}\le a_{kj}\le a_{ij}$, so all four are equal.

**Student:** Okay so they're all equal, so the two saddlepoints are the same. Done?

**Coach:** Almost, but notice what we actually proved: the two saddlepoints have the same **value**. That doesn't automatically mean they're the same **position** in the matrix. Can you think of a matrix where two different positions are both saddlepoints?

**Student:** Hmm, I don't think that can happen. Every example I tried had just one. I think "same value" basically means "same saddlepoint."

**Coach:** I'd push back on that. Try the matrix where every entry is the same, say $\begin{bmatrix}0&0\\0&0\end{bmatrix}$. Each entry is a minimum of its row (ties count, since nothing in the row is smaller) and a maximum of its column. So all four positions are saddlepoints under the "minimal in its row and maximal in its column" definition.

A less trivial one: $\begin{bmatrix}2&2\\1&0\end{bmatrix}$. In row 1, both entries equal $2$, so both are row minima. Column 1 is $2,1$, so $2$ is the max; column 2 is $2,0$, so $2$ is the max. That gives two saddlepoints, at positions $(1,1)$ and $(1,2)$, both with value $2$.

**Student:** Oh. So the statement is false?

**Coach:** It depends on how the definition is read, and it's worth saying this explicitly in your answer:

1. If "minimal" and "maximal" allow ties (the usual meaning of $\le$ and $\ge$), then a matrix **can** have several saddlepoints, but they all have the **same value**. That's what the chain of inequalities proves. This is the version that matters in game theory: the value of the game is unique.
2. If "minimal" and "maximal" mean **strictly** smaller than everything else in the row and strictly larger than everything else in the column, then there is at most one saddlepoint. Proof: suppose $(i,j)\ne(k,l)$ are both strict saddlepoints. If $i\ne k$ and $j\ne l$, the chain above becomes strict somewhere (for instance $a_{ij}<a_{il}$ since $l\ne j$), giving $a_{ij}<a_{ij}$, a contradiction. If $i=k$ (same row, different columns), then both are the strict minimum of the same row, impossible. If $j=l$, both are the strict maximum of the same column, also impossible.

**Student:** Wait, in case 2 when $i\ne k$ and $j\ne l$, why is the first inequality strict?

**Coach:** Because $a_{ij}$ is strictly smaller than every **other** entry in row $i$, and $a_{il}$ is a different entry of row $i$ since $l\ne j$. So $a_{ij}<a_{il}$. The other three inequalities are at least $\le$, so the whole chain gives $a_{ij}<a_{ij}$, which is impossible.

**Student:** Got it. So I should write: with ties allowed, all saddlepoints have equal value (proof by the four-term chain), and give $\begin{bmatrix}2&2\\1&0\end{bmatrix}$ to show the position isn't unique; with strict inequalities, the position is unique.

**Coach:** Exactly. That's a complete and careful answer. One small suggestion: state up front which definition your course uses, and if it's the non-strict one, say clearly that "cannot have more than one" should be understood as "cannot have more than one saddlepoint **value**." Also, your original instinct from the $2\times2$ examples was a good way to explore, but as you saw, small examples can hide both "no saddlepoint" cases and "tie" cases, so always try a degenerate example like a constant matrix.
