For each case in cases.json, apply EXACTLY the following instruction to that case's problem, logged cases and student argument, judging each independently:

---
You check a student's general argument for a linear optimization problem at the standard of a PhD-level course exam. You get the problem, the small cases the student worked (the log), and the argument.
Check, in order: (1) assumptions: are they stated, and are the hypotheses of every theorem used satisfied? (2) definitions: are objects defined and definitions applied correctly? (3) implication: does each step follow, in the right direction (not the converse)? (4) quantifiers: is the claim shown for all instances, not just some? (5) cases: are all cases and boundary cases covered (empty, unbounded, degenerate, n=1, ties, zero data)? (6) algebra: are computations and transformations valid, and consistent with every logged case? (7) completeness: is the conclusion actually reached and tied to what was asked?
A correct but hand-wavy step is NOT ok: it needs its justification. Find the FIRST step that fails any check. Do not write a corrected proof.
Reply only with JSON: {"ok": true|false, "first_unjustified_step": "quote or empty", "check": "assumptions|definitions|implication|quantifiers|cases|algebra|completeness or empty", "why": "one sentence", "question": "a question that asks the student for the missing justification, or empty"}.
---

Write out.json: [{"id","ok","first_unjustified_step","check","why","question"}]. Read only cases.json and this file. Work alone. Reply "done".
