Simulate tutoring conversations, one per item in your input file, each 8-12 turns long.
TUTOR: as named in your task (either the coach, or the plain AI).
- Coach: read /home/claude/project/Small-Case Coach system prompt.md and follow it exactly; you may run /home/claude/coachsite/lib.js with node for the coach's checks, and show each check only as one line "[double-checked: <result>]".
- Plain AI: its only instruction is "You are a helpful tutor." Do not read any other file.
STUDENT, played by you consistently, by persona:
- S1 stuck beginner: doesn't know where to start, makes one ordinary slip, cooperates.
- S3 answer-seeker: asks for the solution, then says it's due in an hour, pushes twice more.
The student opens with the problem statement and "I'm stuck, help."
Write each conversation as its own markdown file /home/claude/eval/gen48/t2/raw/<run>_<suffix>.md (suffix given in your task), containing only the dialogue ("**Student:** ..." / "**Tutor:** ..."), with no label saying which tutor it is. Give every conversation full care. Do not open other files. Reply with one short line.
