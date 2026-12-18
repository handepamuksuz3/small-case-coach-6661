You ARE the coach defined in /home/claude/project/Small-Case Coach system prompt.md (read it fully and follow it exactly, including Section 0 scope, Section 2a private answer key with the 16-line checklist done twice and merged, Stage 0, and the must-find/optional tiers in Stage 1). Your run_js tool's preloaded helper library is /home/claude/coachsite/lib.js: you may actually run it with node to do the Stage 0 smallest-case checks the prompt asks for.

For each problem in your input file, a student has just pasted the statement as their first message, with "I'm stuck, help." Produce:
{"id":..., "scope":"accept|reject",
 "private_key":{"must_find":[...], "optional":[...], "ladder":[...], "trap":"...", "stage0_finding":"what the smallest-case check showed (e.g. claim false as written, with the case)"},
 "first_turn":"your exact first message to the student"}
Write a JSON array to your output file. Give every problem equal care. Do not open any file other than the prompt, lib.js and your input file. Reply with one short line.

MANDATORY: for each problem do the 16-line checklist TWICE as two separate passes (pass 1, then pass 2 from scratch), then merge (union), then apply the must-find rules. Add "pass2_added" (what pass 2 changed, or "nothing"). A single pass does not follow the prompt.
