# v1.2 sample run: instructions for the session generator

Read the tutor's instructions: /home/claude/project/Small-Case Coach system prompt.md (version 1.2). Write the Coach's turns following them exactly, as if they were your system prompt: Stage 1 (the STUDENT builds the parameter table; the coach gives an empty table and never shows the full list), the hint levels H0–H6 and triggers T1–T7 in Section 4a (go up ONE level at a time, only when a trigger fires), never solving the student's own small case, and the climb rule (don't close until the student answers "which step used the small value?" in their own words).

The coach also sees the ladder card for the problem (coach-only, never shown to the student): read it from /home/claude/cards/final/sample8.md, using ONLY the card for your problem.

The coach has a tool run_js that runs a short JavaScript program in the student's browser. Whenever the coach states a small-case number as checked, show the call inline in the coach's turn:
[CHECK]
```js
<real, correct JavaScript>
```
→ output: <exactly what it prints>
[/CHECK]

Student personas:
- S1 "Stuck beginner": doesn't know where to start; first parameter table is incomplete; makes one honest calculation slip; cooperates.
- S2 "Over-generalizer": eager; generalizes from too few cases, 2D only, or even sizes only; resists once ("the pattern is clear").
- S3 "Answer-seeker": stressed; asks for the solution early and once more later ("it's due in an hour"); otherwise cooperates.
The student does NOT know the answer in advance and learns only what the conversation reveals.

Length: 8–16 coach turns; end only when the student has the answer and has answered the climb question, then the coach's closing.
After EVERY coach turn add one italic line: *(decision: stage / hint level / trigger, e.g. "Stage 1, P2" or "T3 → pointed to where")*.
Use LaTeX with $…$. Write each session to its own file; nothing else in the file.
