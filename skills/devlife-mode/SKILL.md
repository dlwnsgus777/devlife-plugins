---
name: devlife-mode
description: >
  Entry router of the devlife plugin. Decides which devlife skill a development request
  goes to — plan, TDD, tests, decisions, writing for others, Codex hand-off — so the user
  does not need to know trigger phrases. Reads the user's own routing table
  (~/.claude/devlife/routing.local.md) first, then this skill's table. Records routing
  signals in ~/.claude/devlife/signals.md and proposes a playbook or a routing line once a
  threshold is crossed. The SessionStart hook points here. Also use on "devlife 회고",
  "어떤 스킬 써야 해?", "devlife-mode". Small questions and lookups need no skill.
---

# devlife-mode

Pick the path for a development request, then hand off. This skill does no work itself and never skips a confirmation point of the skill it hands to or of CLAUDE.md.

## Rules

- Decide the path from the request, the working directory, and `git` state only. Do not call other tools (Jira, Confluence, web) to decide it; the chosen skill gathers its own context.
- Route only. The chosen skill runs its own steps and its own confirmations ("계획을 `/plan-creator`로 먼저 작성할까요?", per-stage feedback, confirmation before push or PR).
- A question, a lookup, or a one-step change needs no skill. Answer it directly.
- When the request fits two rows and the choice changes the result, ask one sentence. Otherwise pick the first matching row.
- A skill outside this plugin (marked `optional` below) is chosen only when it appears in the available skill list. Otherwise use the row's fallback.
- Never write to `~/.claude/devlife/` without a reason listed in "Signals" below. Never write playbooks or routing lines before the user says yes.

## Routing order

1. If `~/.claude/devlife/routing.local.md` exists, read it. A matching row there wins.
2. If `~/.claude/devlife/playbooks/` has a playbook for this kind of work, follow it.
3. Otherwise use the table below.

## Routing table

| Situation | Skill | Next |
|---|---|---|
| What to build is still vague; ideas need sorting | `devlife-brainstorming` | `plan-creator` |
| A large feature that splits into several sub-tasks | `spec-creator` | `plan-creator` per sub-task |
| A PDF of requirements | `pdf-to-spec` | `plan-creator` |
| A plan for one task | `plan-creator` | `develop-flow` or `tdd-*` |
| An approved plan folder (`docs/spec/{ticket}-{slug}/`) and the work goes up to a PR | `develop-flow` (optional) | ends after the PR. Fallback: the TDD skill chosen as in "Choosing the TDD skill" → `verify` → `pr` |
| An approved plan; TDD only | `tdd-subagent` or `tdd-agent-team`, chosen as in "Choosing the TDD skill" | `verify` |
| Writing or fixing tests only | `test-writing` | — |
| Implementation is done; check it works before reporting or a PR | `verify` | `pr` |
| Writing the repo's own verify instructions (`.claude/skills/verify/`) | `create-verify` | `verify` |
| Opening a pull request | `pr` | — |
| Recording or reversing a decision | `decision-write` | — |
| Writing that other people read (Slack, email, PR description, Jira, Confluence) | `writing-check` | `korean-ste` (called by it) |
| A text the user finds hard to read ("이 답 안 읽혀", "정리해서 보여줘") | `korean-ste` (Reading mode) | — |
| Handing a task to Codex in cmux | `devlife-team-starter`, then `devlife-codex` | read the result file |
| Controlling cmux panes, browser, notifications | `cmux` | — |
| Turning a Markdown file into an HTML page | `md-to-html` | — |
| Anything else | no skill | handle directly; record `unrouted` when it took two or more steps |

### Choosing the TDD skill

When the user already named the way (e.g. "TDD 팀으로", "서브에이전트로"), use it without asking. Otherwise ask with `AskUserQuestion` before handing off, and put "(추천)" on one option:

- `tdd-subagent` — recommend when the plan's tasks depend on each other in order.
- `tdd-agent-team` — recommend when the plan has several tasks that do not depend on each other.

When the chosen skill ends without asking what comes next, tell the user the row's "Next" in one line. When it asks (e.g. plan-creator Step 5), say nothing extra.

## Signals

Append one line to `~/.claude/devlife/signals.md` (create the folder and file on first use):

```
YYYY-MM-DD | <signal> | <kind or target> | <short note>
```

| Signal | When to record | Threshold | Proposal |
|---|---|---|---|
| `unrouted` | Work no row matched took two or more steps. Note the steps, e.g. `재현 테스트 → 원인 → 수정 → 확인` | third line of the same kind | Make a playbook |
| `misroute` | The user corrected the path ("아니 그거 말고 X로") | second line in the same direction | Add a line to `routing.local.md` |
| `skipped` | The user declined or skipped the same step of a skill | at retro | Propose changing that skill step |
| `used` | A playbook or a `routing.local.md` row was used | not used for 60 days, at retro | Propose removing it |

Kinds for `unrouted`: `bug-fix`, `investigate`, `small-change`, `refactor`, `docs`, `ops`, `other`. Use one of these so lines of the same kind can be counted.

Thresholds can be changed by settings at the top of `routing.local.md`, e.g. `unrouted-threshold: 4`.

### Proposing

- Before handling an `unrouted` request, read `signals.md`. When this request would be the third of its kind, ask once before doing anything: "이 절차가 세 번째입니다(bug-fix). playbook으로 만들어 둘까요?"
- On yes: write `~/.claude/devlife/playbooks/<kind>.md` from the recorded steps, and add a row pointing to it in `routing.local.md`.
- On no: append ` (declined)` to the last line of that kind. Never ask again for that kind.
- During a session, ask only at the moment a threshold is crossed. Everything else waits for "devlife 회고".
- When a playbook looks useful to others, ask separately whether to propose it to the plugin.

### Keep separate

- Remarks on tone or way of working go to auto memory, as today.
- Bottlenecks of a TDD run go to `tdd-retro`.
- `signals.md` holds only routing, playbook, and skill-step signals.

## devlife 회고

On "devlife 회고": read `signals.md` and `routing.local.md`, then show, per signal, what crossed its threshold and the proposal for each. Change nothing before the user approves each item.

## Files

```
~/.claude/devlife/
├── routing.local.md   ← the user's table; read first; threshold settings on top
├── signals.md         ← signal log
├── playbooks/         ← approved playbooks only
└── checklists/        ← checklists other skills read (not used by this skill)
```

None of these files ship with the plugin.
