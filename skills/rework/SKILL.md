---
name: rework
description: >
  Turns the user's repeated corrections of agent output into their own principles,
  checklists, and routing lines, so the devlife plugin grows to fit the person who uses it.
  Use on "되돌림 기록", "되돌림 분석", "rework", "내가 고친 것 정리해줘", "principle 만들어줘",
  "되돌림 회고". Not for routing signals (devlife-mode "devlife 회고") or reviewing a PR.
---

# Rework

Turn the user's corrections into rules the agent reads next time. A correction the user makes twice is a rule that lives only in their head; this skill moves it into a file.

`SKILL_DIR` is the folder of this file. Records go to `~/.claude/devlife/rework/`.

## Rules

- Run only when called. Never install a schedule or a hook. When the user wants automatic runs, show the command (`python3 SKILL_DIR/scripts/rework.py`) for them to schedule themselves.
- Transcripts never leave this machine. Classification runs through the user's own `claude -p` and counts against their plan, so show the number of calls and ask before classifying.
- Write a principle, a checklist line, a routing line, or a skill edit only after the user approves that item.
- Never edit a plugin skill file: the next plugin update overwrites it. Propose the change as a plugin change instead.
- Leave rows in `rework.md` as they are. The user may fix a wrong row by hand.

## Step 1. Collect and classify

Skip this step when the user only asks to review the records already collected.

1. Count candidates: `python3 SKILL_DIR/scripts/rework.py --dry-run`. Calls = candidates ÷ 30, rounded up.
2. Choose the period. After the first run, the script reads everything since its last run. On the first run (no `~/.claude/devlife/rework/state.json`), ask the user with `AskUserQuestion`:
   - 최근 7일 (추천) — `--hours 168`
   - 전체 기간 — `--all`. Tell them a long history takes many calls (about 150 calls for 4,500 candidates).
3. Ask once: "후보 N개, 분류 호출 M번입니다(구독 사용량을 씁니다). 진행할까요?"
4. Run `python3 SKILL_DIR/scripts/rework.py [--hours 168 | --all]`. When M is more than 10, run it in the background and continue when it ends. A failed batch is skipped and retried on the next run; report how many failed.

The script appends rework rows to `rework.md` and per-day counts to `daily.md` (ratio = rework ÷ the user's inputs, requirement changes excluded).

## Step 2. Read what is pending

1. Run `python3 SKILL_DIR/scripts/rework.py --pending`. It prints the rows added since the last review.
2. Read what already exists, when present: `~/.claude/devlife/principles.local.md` and the principle files it lists, `~/.claude/devlife/checklists/*.md`, `~/.claude/devlife/routing.local.md`.

## Step 3. Group into mistake classes

1. Drop rows whose cause is `요구사항 변경` or `판단 불가`.
2. Group the remaining rows by the kind of mistake, not by wording. "티켓 본문이 있는데 없다고 함" and "컨트롤러 확인 없이 URL 경로 단정" are one class: stating a fact without opening the source.
3. Keep a class when it has two rows or more. One row is an anecdote.
4. When a class matches a rule that already exists (a principle, a checklist line), the rule was missed. Mark the class `기존 규칙 놓침`; its proposal moves the rule one level up in Step 4.

## Step 4. Pick the place

For each class, pick the first place in this order that can stop it. The row's `옮길 곳` is a hint; decide from the rows.

| Order | Place | When | What this skill does |
|---|---|---|---|
| 1 | 검사 | A lint, script, type, or test in the repo could catch it mechanically | Propose it as repo work for `plan-creator`. Build nothing here |
| 2 | principle | A judgment rule that applies across tasks and repos | Write a principle file |
| 3 | 체크리스트 | A reviewer can see it in a diff | Add a line to a checklist that `verify` reads |
| 4 | routing | The right skill was skipped, or the same procedure repeats | Add a `routing.local.md` row or a playbook, in devlife-mode's format |
| 5 | 스킬 수정 | A step or template of one skill caused it | Personal skill (`~/.claude/skills/`): propose the exact edit. Plugin skill: propose a plugin change, write nothing |

A rule that a check enforces does not need a principle. A rule nothing enforces is written as a principle or a checklist line, and its `Enforced by` field says so.

## Step 5. Propose

Show one numbered table and ask which numbers to apply ("1, 3 승인"):

| 번호 | 묶음 | 근거 | 옮길 곳 | 쓸 내용 | 파일 |
|---|---|---|---|---|---|

- 근거: the row count and two quotes with dates.
- 쓸 내용: the exact text to write, in the user's language.
- When no class has two rows, say so and skip to Step 7.

## Step 6. Write what was approved

- **principle**: write `~/.claude/devlife/principles/<slug>.md` and add its row to `~/.claude/devlife/principles.local.md`. Create the file with the header below on first use.
- **체크리스트**: append an item with an ID to `~/.claude/devlife/checklists/<topic>.md`. Create the file with a `# <topic>` title on first use. Then update `Enforced by` of any principle it enforces.
- **routing**: add the row or playbook as devlife-mode's "Proposing" section describes.
- **스킬 수정** on a personal skill: apply the approved edit.
- **검사**: record the proposal as a line in `~/.claude/devlife/rework/proposals.md` with the date and class. It becomes work for `plan-creator`.

Then run `python3 SKILL_DIR/scripts/rework.py --mark-retro`. Run it even when nothing was approved, so the same rows are not proposed again.

## Step 7. Report

- What was written, with each file's absolute path.
- The ratio per week from `daily.md` for the last four weeks: rework ÷ inputs.
- Proposals declined, in one line.

## Formats

`~/.claude/devlife/principles.local.md` — the list devlife-mode reads at the start of a task:

```markdown
# Principles

| Principle | File | Applies when | Rule |
|---|---|---|---|
| 원본 보고 말하기 | principles/check-the-source.md | 있다·없다·된다를 말하기 전 | 코드·티켓·최신 브랜치를 열어 보고 출처를 적는다 |
```

`~/.claude/devlife/principles/<slug>.md` — one principle:

```markdown
# 원본 보고 말하기

Applies when: 있다·없다·된다를 말하기 전
Rule: 코드·티켓·최신 브랜치를 열어 보고 출처를 적는다.
Enforced by: none

## Evidence
- 2026-12-02 order-api: "티켓 본문이 없다고 잘못 확인함"
- 2026-12-05 admin-web: "API 경로를 컨트롤러 확인 없이 단정"
```

## Files

```
~/.claude/devlife/
├── principles.local.md     ← principle list (devlife-mode reads it)
├── principles/             ← one file per principle
├── checklists/             ← checklist files (verify reads them)
├── routing.local.md        ← routing rows (devlife-mode)
└── rework/
    ├── rework.md           ← rework rows (append-only)
    ├── daily.md            ← per-day counts and ratio
    ├── state.json          ← processed ids, last run, last review
    ├── proposals.md        ← approved 검사 proposals
    └── exclude.txt         ← session folder names to skip, one per line (optional)
```

None of these files ship with the plugin.
