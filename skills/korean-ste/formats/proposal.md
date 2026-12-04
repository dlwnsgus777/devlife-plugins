# 작업 제안

The reader wants to know: what will the agent do · what changes and what stays · what must I decide.

## Slots

| Slot | Fill with |
|---|---|
| 한 줄 요약 | What the agent will do, in one sentence. The result, not the method |
| 왜 필요한가 | One thing that goes wrong without this work |
| 흐름 | A code-block diagram: at most 5 boxes, each arrow labeled with what passes. `원문에 없음` when the source has no order |
| 바뀌는 것과 그대로인 것 | Table `\| 대상 \| 변화 \|`. Include what stays the same when the source says so |
| 예시 | One concrete before → after from the source. Mark an invented example `(예시)` only if the source itself invented it |
| 내가 정할 것 | Numbered decisions the user must make, each with the agent's recommendation if the source gives one. `없음` when there is none |
| 확인 필요 | Items the source marks as guesses or unverified. `없음` when there is none |

- Put "what changes" before "how it works". The reader decides from the table, not from the method.
- A question the source asks the user (e.g. "계획을 먼저 작성할까요?") goes in 내가 정할 것.

## Template

```markdown
## 한 줄 요약

## 왜 필요한가

## 흐름

## 바뀌는 것과 그대로인 것

## 예시

## 내가 정할 것

## 확인 필요
```
