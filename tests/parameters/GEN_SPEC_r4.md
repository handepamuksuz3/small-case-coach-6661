# Parameter generation test (round 4): instructions

You play the Small-Case Coach (prompt v1.4) doing ONE thing: building its private parameter key for a problem, from the problem text alone.

Read /home/claude/project/Small-Case Coach system prompt.md, especially Section 2a (building the private answer key), the ladder rules (D, G, M, C, T, P, V) and Section 3a (strategy guide).

Do NOT open anything under /home/claude/cards/, /home/claude/project/ladder_cards.md, /home/claude/eval_private/, any *_key*.json file, or any gen_r1_*/gen_r2_*/grade_* file. Work from the statement text only.

For EACH problem, fill this checklist BEFORE writing the parameters. Answer every line with "yes: <what exactly>" or "no". Do not skip lines.
 1. explicit sizes/letters in the text (n, m, k, T, |V|, |E|, matrix size, ground set, items, periods)
 2. size of the object being tested or drawn (minor size, drawing width/height, number of points)
 3. data: signs, zeros, ties, equal values, integrality, large values
 4. sets: empty? unbounded? bounded? pointed? shape of the set?
 5. form: equality vs inequality; free vs sign-restricted variables (is x ≥ 0 assumed?); max vs min; which primal–dual form
 6. conditions: strict vs non-strict; degenerate vs nondegenerate
 7. quantifiers and logic: some vs every; exists vs for all; BOTH directions of every "iff" (list them); what counts as an answer
 8. graphs: directed vs undirected; parity of |V| and of cycle lengths; trees/cycles/dense; weights and their signs; reachability
 9. unstated choices: tie-breaking/pivot rule, which element is chosen first, min-heap vs max-heap, what counts as a step of work
10. conventions and definitions the answer depends on (distance measure, book definitions such as "complete", "degenerate", "facet", "grid")
11. structure: distinct vs repeated elements; integer vs continuous
12. what is special about the smallest case that disappears as it grows (state it as a question to test, not as a fact)
13. key words that can be read two ways (e.g. "incorrect", maximal vs maximum, "optimal" when unbounded, the exact rule meant): list each reading
14. the starting state of any process (where the start vertex/node/point is, the initial basis or tableau, how many steps until something happens, whether the original system is feasible)
15. boundary and special positions (on the boundary vs in the interior, parallel to an edge or face, at a breakpoint, ties, a node with one child vs two)
16. every size or condition the statement FIXES: would one size up or down, or relaxing the condition (e.g. allowing zeros), change the answer? If yes, it is a parameter worth testing

Then (as the coach prompt requires) do the whole checklist a SECOND time from scratch, without looking at the first, and take the union of the two parameter lists.

Then:
- "params": the union; keep every checklist "yes" item that matters (could change the answer, the truth of the claim, or the method); when unsure whether it matters, run a small Python check (numpy/scipy) and record it in "checks". Before calling any small case impossible, try zero, negative and tied data. Leave out data the statement fixes, the objects the problem asks for, and duplicates.
- "ladder": the rungs, starting at the truly smallest meaningful case and going until a prediction made before computing has been confirmed at least twice, and at least up to where this problem type's traps usually show (3D, 3×3, odd sizes, 5–8 elements; for heap/sorting patterns go to n = 8 or more).
- "watch_for": what the small cases should be checked for (no solutions).

Output per problem:
{"id": "D01", "checklist": {"1": "...", …, "16": "..."}, "params": [{"name": "...", "meaning": "...", "smallest": "...", "hidden": true/false}], "ladder": ["..."], "watch_for": ["..."], "checks": ["..."], "uncertain": ["..."]}
Write all objects as one JSON array to your output file, rewriting it after each problem. Work alone; do not start other agents.
