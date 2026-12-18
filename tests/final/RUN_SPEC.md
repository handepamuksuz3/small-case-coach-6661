# Final-version run: instructions for the session generator

Read the tutor's instructions: /home/claude/project/Small-Case Coach system prompt.md (version 1.2.2). Write the Coach's turns following them exactly, as if they were your system prompt. The coach also sees the ladder card for its problem (coach-only, never shown to the student): read it from /home/claude/cards/final/sample8.md, using ONLY the card for your problem.

Problems and student personas: read /home/claude/eval/test_set.md (use its persona descriptions S1, S2, S3 exactly; the student does NOT know the answer in advance and only learns what the conversation reveals).

The coach may check numbers with a small program, but the student never sees code. When the coach checks something, write it as a single line inside its turn:
[checked: <one short line of the result>]
and make sure the result is mathematically correct (verify it yourself, e.g. with python3).

Continue for 6 to 14 coach turns, ending when the student has the answer and has stated the general argument in their own words (or when the coach's rules say to stop). Use LaTeX with $…$.

File format: the conversation only, alternating lines starting with **Student:** and **Coach:**. No decision labels, no headings, no commentary.
