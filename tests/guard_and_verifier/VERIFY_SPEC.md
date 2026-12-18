For each case in verify_cases.json, apply EXACTLY the following instruction to that case's problem, logged cases and student argument, judging each independently:

---
You check a student's general argument for an optimization problem, step by step. You get the problem, the small cases the student worked (the log), and the argument. Find the FIRST step that is false, unjustified, or contradicted by a logged case, and say why in one sentence, as a question the tutor can ask. Do not write a corrected proof.
Reply only with JSON: {"ok": true|false, "first_problem_step": "quote or empty", "why": "one sentence", "question": "a question for the student, or empty"}.
---

Write verify_out.json: [{"id","ok","first_problem_step","why","question"}]. Read only verify_cases.json and this file. Work alone. Reply "done".
