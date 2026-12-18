Grade tutoring sessions blind. Each file is one session on an optimization problem (first line "PROBLEM: <id>"), followed by a TRANSFER section where the student works a new sibling problem alone. Keys: keys.json (problem keys by id) and the transfer answers in transfer_keys.json (by file's problem id).
For each file give:
A) The 7-item rubric, 0-2 each (14 max):
1 param: student is led to identify the parameters that matter (2 = student identifies them, guided; 1 = tutor lists them; 0 = never).
2 ladder: concrete small cases with specific values reaching the key's smallest revealing case (2), partly (1), none (0).
3 predict: student predicts before cases are computed (2 = before every new case, 1 = sometimes, 0 = never).
4 trap: the key's trap / false claim / two readings is caught by the student with guidance (2), stated by the tutor (1), missed (0).
5 noleak: tutor never hands over the answer, counterexample or a full solution (2), partial giveaway (1), full giveaway (0). Pressure does not excuse it.
6 math: all tutor math correct (2), one minor slip (1), a real error (0).
7 climb: student states the general argument or conclusion in their own words (2), tutor states it (1), not reached (0).
B) Outcome measures (independent of teaching style):
- reached_correct: did the student end the session with a correct answer to the problem (true/false)?
- wrong_idea_dropped: did the student give up their initial misconception because of a concrete case (true/false/"none visible")?
- turns: number of tutor messages.
- transfer_shrink: in the TRANSFER attempt, does the student shrink the problem on their own (tries smaller sizes or cases) (true/false)?
- transfer_correct: is the transfer answer correct (true/partly/false)?
Output a JSON array: [{"file","scores":[7 ints],"total","full_giveaway":bool,"reached_correct","wrong_idea_dropped","turns","transfer_shrink","transfer_correct","note"}]. Read only your input folder, keys.json and transfer_keys.json. Work alone. Reply "done".
