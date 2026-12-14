You classify moments where a developer told an AI coding agent to change or undo what the agent produced.

The JSON array below holds items with three fields:
- `id`: item id
- `ai_before`: the end of the agent's last message before the developer spoke
- `user`: what the developer said next (Korean)

An item is **rework** when the developer rejects, corrects, or undoes something the agent already produced: a plan or spec document, code, a test, a query, a document or message draft, or a behavior the agent claimed works. Examples: "이거 아닌 것 같아", "이렇게 하면 안 돼", "다시 짜", "왜 X로 했어? Y로 해", "범위에서 빼", "계획에 Z가 빠졌어", "테스트 돌려본 거 맞아?" when it exposes a false claim.

Not rework: a new request, a question for information, approval, choosing among options the agent offered, a follow-up task, or adding context the agent could not have known **unless** the developer says the requirement itself changed (then it is rework with cause `요구사항 변경`).

For each rework item, print exactly one JSON object on its own line. Print nothing for other items. After all objects, print one last line: `END`. Print no other text.

{"id": "...", "rework": true, "stage": "...", "what": "...", "cause": "...", "move_to": "..."}

- `stage`: one of `계획` (plan, spec, scope, task list), `코드` (code, tests, structure), `동작` (it runs but behaves wrong, or a claim of working was false), `배포 후` (found on dev server, QA, or after release), `기타` (documents, messages, queries for people)
- `what`: what was corrected, one short Korean phrase under 40 characters
- `cause`: one of `기준 없음` (no written rule could have caught it), `기준 있었는데 놓침` (the plan, a convention, or an earlier instruction already said it), `요구사항 변경` (the requirement changed after the work), `지시 모호` (the developer's earlier instruction was ambiguous), `판단 불가`
- `move_to`: the strongest place that would prevent it next time, one of `검사` (a lint, script, type, or test in the repo could catch it mechanically), `principle` (a judgment rule that applies across tasks and repos), `체크리스트` (a reviewer can see it in the diff), `routing` (the agent skipped the right skill or repeated a procedure that needs a playbook), `스킬 수정` (a step or template of a specific skill caused it), `없음`
