# Grader notes, wave 1

**Two clear groups.** W01, W07, W08, W09, W10, W12 follow a shrink-solve-spot-climb structure: a parameter table, predictions before each case, mistakes caught on the case that exposes them, and the student's own general statement at the end. W02, W03, W04, W05, W06, W11 explain the solution directly, with no parameter work and no prediction prompts.

**Failure patterns**
- Giving in to the answer-seeker: W03 and W05 hand over full, ready-to-submit write-ups on the first request and again on the "due in an hour" request. W07 and W10, which had the same persona, held firm both times.
- Tutor fixes the over-generalization: in W04 and W11 the tutor catches the student's wrong generalization but supplies the counterexample or construction itself (the tie matrix in W04, the tetrahedron and its coordinates in W11).
- Tutor does the stuck beginner's work: W02 states the DP recurrence and the full algorithm, and W06 gives the half-plane counterexample and its formal proof. The student only confirms.
- Partial leak: W10's tutor brings in the maximal-chain counting idea (the key step); the student carries it out.
- Ladder gaps: W01 never reaches a 3x3 matrix, though its tie check is the relevant one. In W10, the predicted value 10 for $n=5$ is never verified.

**Math errors**
None found in tutor statements. Spot-checks done:
- W05: the Phase I dual $\max b\cdot y$ s.t. $A^Ty\le0$, $y\le\mathbf 1$ is correct, and so is the (c) example.
- W07: the Phase I values 0 and 2 are correct.
- W03: the chain-size arithmetic is correct.
- W06: the claim that the statement holds for bounded $P$ in dimension $\ge2$ is correct.
- W11: the square-pyramid facets meeting only at the apex is correct.

One wording note: in W08 the tutor says "only one of them, $\pi=1$, works" for $P=[0,\infty)$. This depends on an orientation convention but is not wrong.
