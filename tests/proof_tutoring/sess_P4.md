**Student:** I need to prove a continuous $f:\Re^n\to\Re$ attains its minimum on a nonempty closed and bounded $S\subset\Re^n$, with the book's definitions. Definition 19.4 says continuous functions map closed sets to closed sets. So $f(S)$ is closed. It's also bounded, so it has a smallest element, which is $f$ of some point. Done?

**Tutor:** [book_lookup: definition 19.4 continuous] -> Definition 19.4 (p. 704, verified, with an intended reading); Theorem 19.2.3; Corollary 19.2.4

**Problem type:** prove a basic theorem from definitions (direct proof; one concrete case to test a step).

Your first step rests on the sentence "$f$ maps closed sets to closed sets". Test it: take $n=1$, $f(x)=e^x$, and the closed set $\Re$. What is $f(\Re)$, and is it closed?

**Student:** $f(\Re)=(0,\infty)$. Its complement $(-\infty,0]$... is it open? At $0$, every ball around $0$ contains positive numbers, so no. So $(0,\infty)$ is not closed. But $e^x$ is continuous. So the book's sentence is wrong?

**Tutor:** Yes. The printed "Equivalently" sentence is a mathematical error in the book: "maps closed sets to closed sets" describes a *closed map*, not a continuous one. The intended reading is: **preimages** of closed sets are closed, i.e. if $S\subset\mathscr{V}$ is closed then $f^{-1}(S)$ is closed. The first sentence of Definition 19.4 (preimages of open sets are open) is correct, and that is the definition you may use.

**Student:** Okay, but my $S$ is also bounded. Maybe for bounded closed sets the image is closed, and my proof survives?

**Tutor:** It might be true, but then it is a new claim needing its own proof, not Definition 19.4. Also note your second step: you said $f(S)$ bounded. Where does that come from?

**Student:** Hmm, I just assumed it. If I can't use the sentence, I don't know $f(S)$ is closed or bounded. I'd have to prove it, which seems as hard as the problem.

**Tutor:** It is the problem in disguise. So let us take a route through what the book does give. The hypothesis is "closed and bounded in $\Re^n$". Is there a book result that converts that into a property defined in terms of open sets?

**Student:** I think Theorem 19.2.1: $S\subset\Re^n$ is compact iff closed and bounded. And compact is Definition 19.6: every cover by open sets has a finite subcover.

**Tutor:** [book_lookup: compact sequence subsequence] -> Definition 19.6, Theorem 19.2.1 (p. 705)

Good, so $S$ is compact. Now, you want to use open covers, and continuity gives you open sets as preimages. Let $m=\inf_{s\in S}f(s)$ (possibly $-\infty$). Suppose, for contradiction, that no point of $S$ has $f(s)=m$. Can you write a family of open subsets of $\Re$ whose preimages cover $S$?

**Student:** If $m$ is finite and never attained, every $s$ has $f(s)>m$, so $f(s)>m+1/k$ for some $k$. Let $O_k=f^{-1}\big((m+1/k,\infty)\big)$. These cover $S$.

**Tutor:** Two things to justify: why is each $O_k$ open, and what does a finite subcover give you?

**Student:** $(m+1/k,\infty)$ is open in $\Re$ (Definition 19.2: around $t$ take $\epsilon=t-m-1/k$), so $O_k$ is open by Definition 19.4's first sentence. Compactness gives $O_{k_1},\dots,O_{k_r}$ covering $S$; with $K=\max k_j$, the sets grow with $k$, so $S\subset O_K$, i.e. $f(s)>m+1/K$ for all $s\in S$. Then $m+1/K$ is a lower bound bigger than the infimum: contradiction.

**Tutor:** Correct. Which case did you leave out?

**Student:** $m=-\infty$. Then take $O_k=f^{-1}((-k,\infty))$; they cover $S$ because $f(s)$ is a real number. A finite subcover gives $S\subset O_K$, so $f>-K$ on $S$, so $m\ge-K$, contradiction. So $m$ is finite and attained.

**Tutor:** And where did you use that $S$ is nonempty?

**Student:** For $m$ to be an infimum of a nonempty set; on $S=\emptyset$ there is no point to attain anything, and the inf is $+\infty$.

**Tutor:** Good. Checking questions: which step of your first attempt failed, and why? And on an exam, how would you check a "continuous maps closed to closed"-type claim by hand?

**Student:** The step "$f(S)$ is closed by Definition 19.4" used the misprinted sentence, which $e^x$ on $\Re$ refutes. Hand check: test any claimed property of continuous functions on a one-line example like $e^x$ or $\arctan x$ on an unbounded closed set. Lesson: continuity pulls open sets back; compactness turns the open cover $\{f>m+1/k\}$ into one set, which contradicts the infimum.

**Tutor:** Your solution, assembled:

**Claim.** Let $f:\Re^n\to\Re$ be continuous and $S\subset\Re^n$ nonempty, closed and bounded. Then there is $t^*\in S$ with $f(t^*)\le f(t)$ for all $t\in S$.

**Proof.**
1. By Theorem 19.2.1, $S$ is compact (Definition 19.6).
2. Let $m=\inf_{s\in S}f(s)\in\Re\cup\{-\infty\}$, well defined since $S\ne\emptyset$. Suppose no $t\in S$ has $f(t)=m$.
3. *Case $m\in\Re$.* For $k\in\mathbb{N}$ let $O_k=f^{-1}\big((m+1/k,\infty)\big)$. The interval is open (Definition 19.2), so $O_k$ is open by Definition 19.4 (preimages of open sets are open). Every $s\in S$ has $f(s)>m$, hence lies in some $O_k$; so $\{O_k\}$ covers $S$. By compactness finitely many $O_{k_1},\dots,O_{k_r}$ cover $S$; since $O_k\subset O_{k+1}$, $S\subset O_K$ with $K=\max_j k_j$. Thus $f(s)>m+1/K$ for all $s\in S$, contradicting that $m$ is the greatest lower bound.
4. *Case $m=-\infty$.* Let $O_k=f^{-1}\big((-k,\infty)\big)$, open as above; they cover $S$ since $f$ is real-valued. A finite subcover gives $S\subset O_K$, so $f>-K$ on $S$ and $m\ge-K$, a contradiction.
5. Hence $m$ is finite and some $t^*\in S$ has $f(t^*)=m\le f(t)$ for all $t\in S$. $\blacksquare$

*Note on the book:* Definition 19.4's printed "Equivalently, $f$ maps closed sets to closed sets" is false ($e^x$ maps $\Re$ onto $(0,\infty)$); the intended reading is that preimages of closed sets are closed. The proof uses only the first sentence.

**Key idea:** if the infimum were not attained, the open sets $\{f>m+1/k\}$ would cover the compact $S$, and one of them alone would, contradicting the infimum. Used: Definitions 19.2, 19.4 (intended reading), 19.6; Theorem 19.2.1 (this proves Corollary 19.2.4).
