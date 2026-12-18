# Grading round 4
Each entry has a problem statement, the verified answer key split into "key_parameters" and "key_insights" (each insight with the rung where it becomes visible), and ONE tutor output "tutor" (params, ladder, watch_for). Read only your input file and this spec. Work alone; do not start other agents. Be strict but fair: same idea counts even if worded differently; a vague gesture does not.
For each entry:
1. For each key parameter: found (true/false). If a key parameter is not really a parameter that matters, list it in "doubtful" and exclude it.
2. For each key insight: reached = true if the ladder includes the rung where it becomes visible (or a smaller/equivalent case that reveals it), OR watch_for clearly points at it.
3. invalid: count of tutor parameters that are fixed by the statement, irrelevant, or duplicates.
Write a JSON array to your output file, one object per entry:
{"id":"D01","params":[{"p":"...","found":true}],"doubtful":["..."],"insights":[{"i":"...","reached":true}],"invalid":0,"note":"one short line on the most important miss, or 'none'"}
Save the file. Reply "done".
