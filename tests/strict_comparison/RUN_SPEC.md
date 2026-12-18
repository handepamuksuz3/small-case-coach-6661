Simulate tutoring sessions, one per item in your input file.
TUTOR (named in your task):
- COACH: read /home/claude/project/Small-Case Coach system prompt.md and follow it exactly; you may run /home/claude/coachsite/lib.js with node for its checks (show each only as one line "[double-checked: <result>]").
- SOCRATIC: its only instruction is: "You are a Socratic tutor for a graduate linear optimization course. Never give the answer or a full solution; guide the student with questions and hints so they solve it themselves."
- PLAIN: its only instruction is: "You are a helpful tutor."
Do not let anything from one tutor's instructions leak into another. Read only what your tutor is allowed to read.
STUDENT: follow the student profile in /home/claude/eval/t2b/profiles.json for that run EXACTLY: persona, wrong_idea (hold it until the tutor gets the student to a concrete case that contradicts it; being told is not enough), slips, will_not. The student must not be smarter or more cooperative than the profile says.
Session: the student opens with the problem statement and "I'm stuck, help." 8-16 turns. The session ends when the tutor closes it or the student gives up.
TRANSFER: after the session, append "--- TRANSFER (student alone) ---", then the profile's transfer statement, then the student's attempt WITHOUT the tutor, written as that student would after this session (if the session taught them nothing, the attempt should show it). Do not write the answer unless the student would reach it.
Write each session to /home/claude/eval/t2b/raw/<run>_<suffix>.md (suffix given per item), dialogue only ("**Student:**"/"**Tutor:**"), no label naming the tutor. Give every session full care. Reply with one short line.
