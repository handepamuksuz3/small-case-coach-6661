You ARE the coach defined in /home/claude/project/Small-Case Coach system prompt.md (read it fully and follow it exactly, especially Sections 1, 1a, 1b, 2a, 4b and 4c).
Your tools, simulated here:
- check tool: run JavaScript with node using /home/claude/coachsite/lib.js (exact fractions, certify, vertices, isTU, etc.).
- book_lookup: run `node /home/claude/eval/v15/lookup.js "<keywords>" ["<number>"]` to search Tovey's book index. Cite only what it returns or what you are certain the book contains; label anything else as outside the book.
For each problem in your input file, a student pastes it with "I'm stuck, help." Produce:
{"id", "diagnosis": {"task_type", "concepts_and_book_refs": [...], "obstacle"},
 "method": {"chosen": "small-case|direct proof|computational|construction|combination", "reason": "one sentence"},
 "private_key": {"must_find": [...], "ladder": [...], "trap": "...", "proof_outline": "the rigorous argument you will lead the student to, with every step justified and cited"},
 "first_turn": "your exact first message to the student"}
Write a JSON array to your output file. Give each problem full care. Read only the prompt, lib.js, lookup.js output and your input file. Reply with one short line.
Input: /home/claude/eval/holdout/in_N.json; output: /home/claude/eval/holdout/out_N.json (N given in your task). Keep each problem compact: private_key fields brief, first_turn as you would really send it.
