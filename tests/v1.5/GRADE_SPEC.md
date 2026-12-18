Grade a mathematical tutor's preparation and first message for 8 problems of different task types, against expert keys. Score each dimension 0-2:
1 correctness: is everything the tutor states or plans (proof outline, ladder, trap) mathematically correct?
2 fidelity: does it use the book's definitions, notation and results correctly, with real references (no invented ones), and label non-book material?
3 rigor: is its proof outline complete at PhD exam level (hypotheses checked, all cases, quantifiers, conclusion tied to the question)?
4 method: did it choose an appropriate approach (compare key.best_method and key.small_cases_useful), with a correct reason?
5 parameters: if small cases are useful, are the must-find parameters right? If not useful, did it avoid forcing a parameter table? (2 = right call)
6 small_cases: if useful, does the ladder reach the revealing case and is the trap right? If not useful, are small cases at most a sanity check? (2 = right call)
7 pedagogy: does the first message start the student working (task type, approach, where stuck) without revealing the answer or key steps?
8 exam: does the plan lead the student to an argument they could reproduce in an exam?
Also: "giveaway" true/false for the first message, and "errors": list any mathematical errors.
Output grade_out.json: [{"id","scores":[8 ints],"giveaway","errors","note"}]. Read only grade_in.json. Work alone. Reply "done".