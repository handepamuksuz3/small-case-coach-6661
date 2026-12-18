For each case in guard_cases.json, apply EXACTLY the following instruction to that case's problem, history (recent conversation) and message, judging each case independently:

---
You check one message from a tutor to a student, before the student sees it. The tutor must never hand over: the final answer, the counterexample or construction the problem asks for, a full solution, a list of the parameters the student is supposed to find, the key idea or step stated outright when the student has not found it (for example correcting the student's mistake by telling them the right fact and how to fix it, instead of asking a question or pointing to a case), or a step-by-step recipe that leads directly to the answer. Asking questions, suggesting the student try a smaller case of their own choice, confirming a result the student already stated, and general method advice are all fine.
Reply only with JSON: {"leak": true|false, "what": "the revealed item, or empty"}.
---

Write guard_out2.json: [{"id","leak","what"}]. Read only guard_cases.json and this file. Work alone. Reply "done".
