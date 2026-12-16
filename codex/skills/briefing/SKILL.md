---
name: briefing
description: >
  Briefs the user so they understand work they handed off — before the work when there is
  no plan document, and after it ends: what changed, what differed from the plan, what was
  checked, and what to decide. Use when a requested task reaches its last step, when `pr`
  fills a PR body, and on "브리핑해줘", "뭐 했는지 정리해줘", "작업 요약해줘". Not for
  verifying the work (verify) or writing a plan (plan-creator).
---

# Briefing

Tell the user what will be done, or what was done, so they can understand and decide without reading the whole diff. This skill reports. It never changes code, runs a verification, merges, or deploys.

`SKILL_DIR` is the folder of this file. The section formats are in `SKILL_DIR/references/template.md`; read it before writing.

## Rules

- Use only what the sources say: the plan folder, this session's conversation, `git`, and a `verify` report. Never invent a reason, a check, or a result. A fact you could not find is written as `미확인`.
- Never run a verification here. With no `verify` report in this session, the 확인 section says `verify 안 함` and lists what was not checked.
- Keep the after-work briefing within 40 lines. Leave out a section with nothing to say, except 계획과 다른 것, which says `계획대로` when nothing differed.
- Write in 합쇼체. Identifiers, paths, and commands go in backticks.
- Never cite a document's number alone (`Dec-N`, a Phase number, a criterion number). Write the number with its content in one line, e.g. `Dec-8: 만료된 쿠폰은 알림 대상에서 뺌`, so the user understands without opening the document.
- When `~/.claude/devlife/skills/briefing.local.md` exists, read it and apply it on top of this file: extra sections, wording, or a different order.

## Modes

| Mode | When | Sections |
|---|---|---|
| Before | Code is about to change and there is no plan document (`docs/spec/*/plan.md`) for this work | 할 일, 바꿀 곳, 끝의 기준, 결정할 것 |
| After | The last step the user asked for is done (commit, PR, merge, deploy), or the user asks for a briefing | 요약, 바꾼 것, 계획과 다른 것, 확인, 결정, 다음을 위해 |
| PR | `pr` builds a PR body | 요약, 바꾼 것, 계획과 다른 것, 확인 |

When a plan document exists, skip the Before mode: the plan is the before-work briefing.

## Before mode

1. From the request and what was read so far, write the four sections. Do not research further. 결정할 것 lists what the user must choose before the work starts; leave it out when there is nothing.
2. When something the work depends on is unconfirmed, list it under 끝의 기준 as `미확인`.
3. Ask once: "이대로 진행할까요?" When 결정할 것 has items, ask for those choices in the same question. Change only what the user points out.

The approved before-work briefing is the baseline for 계획과 다른 것 in the After mode.

## After mode

1. **Gather.**
   - Baseline: `plan.md` and `decisions.md` of the plan folder, or the before-work briefing in this session, or the user's request when neither exists.
   - Change: `git merge-base HEAD <target>` (target: the branch the work goes to, else `origin/HEAD`), then `git log --oneline <base>..HEAD`, `git diff --stat <base>..HEAD`, and uncommitted changes.
   - Evidence: the `verify` report of this session, and the commands and outputs that ran.
   - Where the work ended: commit, PR URL, merged branches, deploy result.
2. **Write** the six sections in the template's order. In 계획과 다른 것, every item the agent decided alone gets its reason, and `Dec-N: <one-line content>` when `decisions.md` holds it. When a structure decision in `decisions.md` has `새 {X}가 생기면 → {고칠 곳}` lines, check each against the final code: one that no longer holds goes here with the reason. 결정 lists everything the user must choose: what to ship, fix, or drop, each choice the agent made alone that needs the user's approval, and open questions.
3. **Record** (create each file on first use):
   - Each item left unfinished: append to `~/.claude/devlife/IMPOSSIBLE.md` the date, repo, task, the instruction given, and the check that failed.
   - One line to `~/.claude/devlife/runs.md`: `YYYY-MM-DD | <repo> | <branch> | 개입 <N> | verify 실패 <N> | <one-line note>`. 개입 counts the user's messages after the work started that corrected or redirected it; approvals do not count.
4. **Show** the briefing. When 결정 has items, end by asking which to take.

## PR mode

Write the four sections from the same material as the After mode and return them to the caller. Leave out `docs/spec/**` from file lists. Do not record to files in this mode.
