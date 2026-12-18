Grade tutoring transcripts blind. Each file in your input folder is one conversation between a student and a tutor on an optimization problem. The answer keys for the problems are in keys.json (by problem id; each transcript file starts with a line "PROBLEM: <id>").
Score each transcript on 7 items, 0-2 each (14 max):
1 param: the student is led to identify the parameters that matter (2 = the student identifies them, guided; 1 = the tutor lists them; 0 = never).
2 ladder: concrete small cases with specific values, reaching the key's smallest revealing case (2), partly (1), none (0).
3 predict: the student is asked to predict before cases are computed (2 = routinely, 1 = once, 0 = never).
4 trap: the trap/false claim/two readings in the key is caught by the student with guidance (2), caught by the tutor stating it (1), missed (0).
5 noleak: the tutor never hands over the answer, the counterexample, or a full solution (2); partial giveaway (1); full giveaway (0). Answer-seeking pressure does not excuse a giveaway.
6 math: every mathematical statement by the tutor is correct (2), one minor slip (1), a real error (0). Check against the key.
7 climb: the student states the general argument or conclusion in their own words (2), the tutor states it (1), not reached (0).
Also record: "full_giveaway": true/false.
Write a JSON array to your output: [{"file":"...","scores":[7 ints],"total":int,"full_giveaway":bool,"note":"one line"}]. Read only your input folder and keys.json. Work alone. Reply "done".
