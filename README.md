# Small-Case Coach (IE 6661 final project)

- **Live coach:** https://claude.ai/artifact/N8NPz3DHmHyTtRuFZXQ2e7
- **Demo:** https://claude.ai/artifact/Hks8NHcuFadMd2cX6FTMSW
- **Report:** https://claude.ai/artifact/2L398mm8h5YJB37qNxmDrc
- **One-page overview:** https://claude.ai/artifact/CAjMqDwGcaRXMT8RkLAjfE

## Contents
- `Small-Case Coach system prompt.md`: the coach, v1.5.2. Paste it into any AI chat, then paste a problem.
- `lib.js`: the tested exact-fraction helper library used by the live page. Tested against SciPy on 300 random LPs and against exact Python on 200 random polyhedra, with 0 failures.
- `small_case_lab.py`: brute-force checks for the demo numbers.
- `cards/`: 97 ladder cards.
- `card_checks/`: one script per card batch; each ends with "FAILURES: 0".
- `prompt_versions/`: earlier prompts (1.1 through 1.5.2).
- `tests/`: blind-test transcripts and grades for each version, the parameter-key tests (round 4 plus the must-find tagging), the scope and no-card test, and the v1.4.1 behaviour check.
- `lib_tests/`: library tests (hand cases, title, natural-question and fresh-question retrieval tests t7-t9, 300 random LPs against SciPy, 200 polyhedra, certificates for all 300 LPs) and `regression_cases.json`, the behaviours that once failed and must keep passing.
- `tests/generality/`: 46 new problems with verified keys; Tier 1 (first step) and Tier 2 (full conversations) results.
- `tests/strict_comparison/`: coach vs Socratic tutor vs plain AI with independent student profiles, graded blind by a different model, plus the key audit and the scope tests. The `*_map.json` files unblind the session names.
- `defs.json`: the 65 book definitions built into the live coach (short excerpts from Tovey's book; remove before any public release).
- `tests/guard_and_verifier/`: tests of the leak guard (23 real tutor messages) and the argument checker (8 arguments with planted flaws), with the true labels.
- `tests/card_value/`: the same 6 carded problems run with and without their card, graded blind.
- `book_kb.json`: the searchable index of the book used by the live coach's `book_lookup` tool (definitions, theorems, lemmas, propositions, corollaries, examples, algorithms, exercises with sections; built by `book_build/`; each core item has the printed statement and, for 18 items, the intended reading where the book has a misprint; private, remove before any public release).
- `tests/v1.5/`: the task-type benchmark (8 problems, 8-dimension rubric), the strict argument-checker test, the leak-guard test with assembled solutions, and two full sessions ending in an assembled solution.
- `tests/book_audit/`: the rebuild of the book index from page images. Transcriptions (`out_*.json`), independent checks (`v_out_*.json`, all 8 batches; all 193 core items verified), manual fixes, and the merge script.
- `book_build/`: reproducible build of `book_kb.json`. Run `python3 build_index.py`, then `python3 validate_index.py` (expected: 544 items, 193 core all verified, 18 corrected readings, VALIDATION FAILURES: 0).
- `tests/proof_tutoring/`: four full proof-tutoring sessions (Ch. 4, Ch. 11, the Theorem 7.1.1 and Definition 19.4 misprints) with blind grades from a different model (62/64).
- `tests/holdout/`: the one-time run on the 37 held-out problems with its blind grades.
