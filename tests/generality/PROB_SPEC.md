# Write new test problems with verified answer keys

Purpose: to test whether a tutoring prompt generalizes to problems it has never seen. You write problems AND private answer keys. The tutor will never see your keys.

Scope: syllabus topics of a graduate linear optimization course: LP geometry (polyhedra, vertices, degeneracy, polarity, convexity), LP duality and sensitivity, the simplex method, LP formulation, integer programming and LP relaxations, total unimodularity, network/graph problems (matchings, paths, flows, trees), posets/antichains/Dilworth, algorithms and complexity. Use n = 1, 2, 3 style dimensions and graphs with specific vertex/edge counts where natural.

Rules for each problem:
- A self-contained statement of 1 to 5 sentences, the way a textbook exercise reads. It must not copy any textbook's wording.
- Use $...$ for math in statements.
- Every claim in your key must be VERIFIED by running code. Use /home/claude/coachsite/lib.js with node (exact fractions: vertices, lp, det, isTU, points01, tuples, subsets, maxMatching, cycle, path, complete, allGraphs, antichains, maxAntichains, counterexample) or python3 -I with fractions/itertools/scipy. Put the check code in your batch's checks file, and make it end by printing "FAILURES: 0". A claim you cannot verify by code must be marked "hand" with a one-line reason.
- Problems must be correct as you state them (for a "false" problem the falsity must be real and shown by a verified smallest counterexample).

Key fields (JSON):
{"id":"G01","category":"altered|new|other_source|trick","topic":"...","statement":"...",
 "truth":"true|false|open-ended|off-topic",
 "must_find":["at most 4 parameters the student can SET before solving, without which the insight cannot be seen"],
 "optional":["other parameters"],
 "smallest_revealing_case":"the smallest case where the key insight (or the counterexample) appears",
 "insight":"one sentence",
 "trap":"where small cases mislead, if any",
 "verified":"which checks verify which claims"}

Categories:
- altered: take a classic exercise idea from the topics and change one thing (a size, a condition, a sign, the dimension). About half the altered problems must become FALSE.
- new: an original problem in textbook style.
- other_source: a problem in the style of another well-known LP/combinatorial optimization text or course (state it in your own words, with your own numbers).
- trick: one of these: a claim that is false as written; a missing condition; a word that can be read two ways; a problem that does not shrink well (asymptotic); a problem that looks like LP but is off-topic (e.g. a probability or calculus question dressed in LP words). Off-topic ones get truth "off-topic" and empty must_find.

Mix the topics: no topic more than 4 times in your batch.
Write your keys to the output JSON file (a JSON array) and your checks to the checks file. Run the checks and make sure they print FAILURES: 0. Work alone, do not start other agents, do not read any other files in /home/claude/eval, /home/claude/cards, or /home/claude/eval_private. Reply with one short line.
