---
name: korean-ste
description: >
  Controlled Korean for technical text, adapted from ASD-STE100 (Simplified Technical
  English). Two modes. Reading mode rewrites a hard-to-follow text — a pasted message, an
  agent's answer — into a fixed format (설명, 작업 제안, 조사 결과) with strict sentence
  rules, so the user understands it at a glance. Sending mode fixes text that goes to
  others (Slack, Confluence, runbooks, incident reports, error messages, release notes,
  prompts) in place, keeping its form: one term per thing, one speech level, short
  unambiguous instructions. Deterministic scripts (scripts/lint.py, scripts/check.py) check
  the measurable rules. Called by writing-check, or directly on "korean-ste", "STE로 정리해줘",
  "읽기 쉽게 바꿔줘", "이 답 안 읽혀", "무슨 말인지 모르겠어", "장황해", "정리해서 다시 보여줘",
  "용어 통일해줘", "표현 통일해줘", "런북 점검해줘", "장애 보고서 점검해줘", "오류 메시지 다듬어줘",
  "릴리스 노트 점검해줘". Not for marketing copy, blog posts, or tone-only polishing.
---

# Korean STE

Controlled Korean for technical text. It does two jobs:

1. **Consistency** — inside one document, the same thing is written the same way.
2. **Sentence rules** — in documents people act on under pressure, each sentence is short and holds one instruction.

## Modes

| Mode | When | Output |
|---|---|---|
| Reading | The user calls this skill directly on text they want to understand: pasted text, "이 답", an agent's answer, a file they only read | The text rewritten into one format from `formats/`, `strict` rules applied |
| Sending | writing-check calls this skill; the text is a document being written or edited in a file; or the user says it will be sent ("보낼 거야", "포맷 없이") | The same text in its own form, fixed by the profile's rules |

When a direct call is unclear, use Reading mode.

Rules a regex can count are checked by `scripts/lint.py`. Rules that need judgment are checked by reading. The linter result is the source of truth for the rules it covers: do not skip a finding because the text "reads fine".

## Rules You Must Keep

- Sending mode: check only the text being newly written or appended now. When appending to an existing document, check and fix only the appended part. Never change content already in the file.
- Reading mode: never edit the source file. Print the rewrite only.
- Never change facts, numbers, dates, proper nouns, quotes, or code. Code blocks and inline code are out of scope.
- Never invent a missing condition, value, or time. Mark it `[확인 필요]`.
- In the `strict` profile, short and uniform sentences are intended. Ignore rhythm advice such as "mix short and long sentences".

## Profiles

| Profile | Documents | Rules |
|---|---|---|
| `strict` | Runbook, incident report, error message, release note, prompt or skill instructions | Consistency + all sentence rules |
| `standard` | Slack message, general documents (Confluence, PR description, Jira ticket) | Consistency + `LEN` at 25 어절 |
| `consistency` | Email, review comment, anything else | Consistency only |

Reading mode always uses `strict`. In Sending mode, when the caller names a profile, use it. Otherwise pick it from the document type. If the type is unclear, ask the user.

## Consistency Rules (every profile)

| Code | Rule | Example fix |
|---|---|---|
| `TERM` | One thing, one term. Use the canonical term from the term map. | "배포 / 릴리스 / 반영" → "배포" |
| `STYLE` | One speech level per document: 합쇼체, 해요체, or 해라체. | "~한다" in a "~합니다" document → "~합니다" |
| `UNIT` | One spelling and one spacing per unit. Thousands separators everywhere or nowhere. | "10분, 30 min" → "10분, 30분" |
| `CODE` | An identifier written in backticks once is written in backticks everywhere. | userId → `userId` |

One word, one meaning: do not use one term for two different things in the same document (e.g. "배포" for both the build artifact and the release action). The linter cannot see this — check it while building the term map.

## Sentence Rules

| Code | Rule | Profile |
|---|---|---|
| `LEN` | A sentence has at most 20 어절 (`standard`: 25). Split long sentences. | `strict`, `standard` |
| `MULTI` | One action per sentence, in instructions and descriptions alike. "재시작하고 로그를 확인한 뒤 알림을 보낸다" becomes three numbered steps; "원인을 찾고 롤백했다" becomes two timeline entries. A chain that is not a sequence of actions ("값이 크고 느리다") stays, with its reason listed in step 5. | `strict` |
| `COND` | The condition comes before the instruction. "X를 실행한다. 단, Y이면 실행하지 않는다" → "Y이면 X를 실행하지 않는다. 그 밖에는 X를 실행한다." | `strict` |
| `VAGUE` | Replace vague qualifiers (적절히, 필요 시, 가능하면, 하도록 한다) with the real condition and action. If the real condition is unknown, mark `[확인 필요]`. | `strict` |

When splitting a sentence:

- Keep the manner and the object of an action (순차적으로, 즉시, which pod) in the same sentence as that action. "파드를 재시작한다. 파드는 순차적으로 재시작한다." → "파드를 하나씩 순차적으로 재시작한다."
- Do not add a step or an instruction the original does not have. If one seems needed, mark `[확인 필요]` instead.

Also check by reading, in `strict`:

- Each instruction names its object. "재시작한다" → "`api` 서버를 재시작한다".
- An incident report states time, scope with numbers, cause, and the time of each action (e.g. rollback).
- An error message states what failed, the value involved, and what the reader changes to fix it.

## Reading Mode

`SKILL_DIR` is the folder of this file.

1. **Take the source.** "이 답", "방금 답", or no target named → the previous assistant message, verbatim. Pasted text or a file path → that text. Work from the full source, never from memory of a summary.
2. **Pick the format.** Read the chosen file. If the user names a format, use it.

   | Source | Format | File |
   |---|---|---|
   | Proposes work, a change, or a plan, or asks for approval | 작업 제안 | `formats/proposal.md` |
   | Reports what an investigation found, with sources | 조사 결과 | `formats/report.md` |
   | Explains what something is or how it works | 설명 | `formats/explanation.md` |

3. **Fill the slots.** Write every slot of the template, in its order, under its exact heading.
   - Use only what the source says. Never add facts, steps, options, or reasons.
   - Keep every fact, number, path, identifier, decision, and question to the user.
   - Keep uncertainty. "아마", "추측", "확인 못 함" in the source become `[확인 필요]` on that item.
   - Drop repetition, filler, meta-talk ("정리하면", "앞에서 말했듯"), decorations (Insight boxes, emoji, `:bulb:`), and sign-offs.
   - A slot the source does not cover gets exactly `원문에 없음`. Never remove a slot.
   - Speech level: 합쇼체 in every sentence.
   - Apply the `strict` rules below. Split sentences inside the same slot, never into new headings.
   - Identifiers, paths, and commands go in backticks every time.
   - When the source calls one thing by several names, use the name it uses first. Do not ask for a term map.
   - Tables are not linted. Keep each cell a short noun phrase.
4. **Check.** Write the result to a temporary file (the session scratchpad when there is one) and run:

   ```bash
   python3 SKILL_DIR/scripts/check.py --format explanation|proposal|report <file>
   ```

   `[SLOT]` is a missing, extra, out-of-order, or empty heading. `[LEVEL]` is a sentence that is not 합쇼체. Other codes come from `lint.py`. Fix and run again until it prints `total 0`. A finding may stay only when fixing it would change a quote, a code span, or a fact.
5. **Show.** Print the checked file content, with one change: write each `## 제목` heading as `**제목**` on its own line. Do not wrap the result in a code block. Print nothing before the first slot. Add one line `> 남긴 지적: L12 MULTI (인용문)` after it only when a finding stayed.

Do not answer the source's question or continue its work. Only rewrite it. Do not mix two formats in one result.

## Sending Mode

1. **Pick the profile** from the table above.
2. **Build the term map.** Read the whole document, including the content already in the file, and build the map from its terms. Apply the map only to the new part. When appending, the new part also follows the existing content's speech level (`STYLE`). Group the expressions that refer to the same thing. The canonical term is the one the project glossary `docs/glossary.md` defines; if it has none, the one the document uses first. Write the groups to a temporary file, one line per group:

   ```
   - 배포: 릴리스, 반영
   - 사용자: 유저, 회원
   ```

   Apply the map without asking. Skip this step when no group has a variant.
3. **Run the linter.** If the text is not a file yet (a Slack draft), write it to a temporary file first. When appending to an existing document, write only the appended part to a temporary file and run the linter on that file. Pass `docs/glossary.md` too when it exists.

   ```bash
   python3 <this skill's directory>/scripts/lint.py --profile <profile> --terms docs/glossary.md --terms <term map> <document>
   ```

4. **Fix every finding**, then the reading checks of the profile.
5. **Run the linter again.** Repeat until it prints `total 0`, or every remaining finding has a reason to stay (e.g. a quoted log line). List those reasons.
6. **Show.** Show only the fixed text. For a file, edit it and say so in one line. Do not list changes or linter counts. Unknown facts stay in the text as `[확인 필요]`. A caller such as writing-check uses this fixed text as is.
