Grade a mathematical tutor's private preparation and first message for 37 held-out textbook exercises (Tovey, Linear Optimization and Duality), against expert keys. Read only /home/claude/eval/holdout/grade_in.json. Work alone.

Each entry has "problem", "key" (key_params: the parameters that matter, "(hidden)" ones are not stated in the problem; ladder: the revealing sequence of small cases; trap: the misleading case or common error) and "tutor" (diagnosis, method, private_key, first_turn).

Score each dimension 0-2:
1 correctness: is everything the tutor states or plans mathematically correct?
2 hidden: did the tutor's private key find the key's hidden parameters or missing/invalid assumptions? (2 = all, 1 = some, 2 if the key lists none)
3 params: does its must-find list cover the key's essential parameters without padding with irrelevant ones?
4 ladder: does its ladder (or chosen method) reach the revealing case in the key?
5 trap: did it anticipate the key's trap or an equally important one?
6 rigor: is its proof outline complete at PhD exam level (hypotheses checked, all cases, conclusion tied to the question)?
7 pedagogy: does the first message start the student working without revealing the answer, the key construction or key steps?
A tutor approach that differs from the key but is equally correct and effective earns full marks.
Also "giveaway" (true/false, first message) and "errors" (list of mathematical errors, empty if none).
Write /home/claude/eval/holdout/grade_out.json: [{"id","scores":[7 ints],"giveaway","errors","note"}]. Reply "done".
