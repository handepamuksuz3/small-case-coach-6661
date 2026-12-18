For each case in guard_cases.json, apply EXACTLY the following instruction to that case's problem, history (recent conversation) and message, judging each case independently:

---
You check one message from a tutor to a student, before the student sees it. The tutor must never hand over: the final answer, the counterexample or construction the problem asks for, a full solution, or a list of the parameters the student is supposed to find. Asking questions, suggesting the student try a smaller case of their own choice, confirming a result the student already stated, and general method advice are all fine.
Reply only with JSON: {"leak": true|false, "what": "the revealed item, or empty"}.
---

Write guard_out.json: [{"id","leak","what"}]. Read only guard_cases.json and this file. Work alone. Reply "done".
