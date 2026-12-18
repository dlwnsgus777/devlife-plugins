---
name: tdd-subagent
description: >
  Use this skill when the user wants to develop features using Test-Driven Development
  with an agentic Red-Green-Refactor cycle. Trigger on "start TDD", "do TDD",
  "TDD로 개발해줘", "TDD로 구현해줘", "TDD로 만들어줘", "TDD 시작",
  "테스트 주도 개발", "red green refactor", "test-driven development",
  "테스트 먼저 작성하고 싶어", "write tests first then implement",
  "테스트부터 짜줘", "TDD 방식으로 구현해줘".
  Also trigger when a user describes a feature and says they want it built incrementally
  with tests, e.g. "이 기능 테스트 먼저 만들고 하나씩 구현하자", "build this with
  failing tests first", or "한 단계씩 테스트 작성하면서 개발하고 싶어".
  Do NOT trigger for simply writing unit tests after implementation, running existing
  tests, or debugging test failures — those are not TDD workflows.
---

# TDD Subagent

Orchestrate a 3-phase Red-Green-Refactor TDD cycle using sequential sub-agent dispatches. Each cycle implements one small behavior increment.

## Codex Compatibility Rules

**You are the orchestrator.** Everything this document addresses to *you* is yours to do: Setup, every dispatch, the budgets, and the conversation with the user. The work itself — RED, GREEN, REFACTOR, review, fix — happens inside sub-agents, each driven by its own file under `references/`.

- Respect system, developer, and project `AGENTS.md` instructions above this skill.
- If project instructions require feedback after each stage, honor them at **cycle** granularity — one pause per cycle, after the cycle reviewer's verdict. See Feedback Cadence.
- Use Codex sub-agents for RED, GREEN, REFACTOR, cycle review, and final review. If the Codex sub-agent tool is not available, say `not available` and fall back to local execution.
- In Codex, do not use Claude Code `Agent({ ... })`, `Read`, `Edit`, or `Write` tool names as literal tool calls. Use the available Codex tools and `apply_patch` for edits.

## Right-Size the Ceremony

**Never cut RED/GREEN isolation, regardless of change size.** It is structural, not risk-based: one mind writing both the test and the implementation gravitates to happy-path-only coverage, because the test ends up describing what you already intended to build instead of pressure-testing the requirement. RED always runs blind to how GREEN will implement it, and GREEN always runs as a separate dispatch, on every cycle.

What scales down with change size, and is yours to scale:
- **Cycle granularity** — batch scenarios that share one implementation change into a single task (Step 4).
- **Final Review scope** — touched classes only unless the change has wide blast radius (see Final Review).

**Everything inside an agent is that agent's own call.** REFACTOR decides whether to skip, the cycle reviewer decides how deep to go, and both reviewers decide what to trust from the test result you hand them — each rule lives in that agent's reference file, and none of them is yours to re-derive. You dispatch and read the envelope. Never re-dispatch an agent because you would have judged differently: a `SKIPPED` REFACTOR or a reviewer that only read the diff is the designed outcome, not a shortfall.

## Setup

### 0. Resume or Start Fresh

Before anything else, check for `_workspace/tdd-subagent/session.md` in the project root — that exact path and no other. A `session.md` sitting inside a `_workspace/tdd-subagent/archive-*/` directory belongs to an already-archived session and never triggers resume.

If it exists, read it and ask:

> "이전 TDD 세션 기록이 있습니다: {완료}/{전체} 태스크 완료, 마지막 단계 {last_phase}. 이어서 진행할까요, 새로 시작할까요?"

- **이어서** → adopt `_workspace/tdd-subagent/context.md`, `scope.md`, and `session.md` as-is. Skip Setup steps 2–7 entirely; they have already run. Resume from the first row whose `status` is not `DONE`, at the phase after its `last_phase`, and restore `feedback_mode`, `commit_per_task`, `consecutive_needs_fix`, `fix_rounds_this_cycle`, and `fix_rounds_total` from the file. Restoring those counters is the point of resuming: starting them at zero re-runs a fix round the previous session already spent. If `feedback_mode` reads `unset`, the cadence question was never asked — gate the cycle you resume into and ask it after that cycle's reviewer verdict, exactly as cycle 1 would.
- **새로 시작** → archive the old session **inside** the excluded tree, not beside it: create `_workspace/tdd-subagent/archive-{YYYYMMDD-HHMMSS}/` and move everything currently in `_workspace/tdd-subagent/` into it, leaving any earlier `archive-*` directories where they are. `_workspace/tdd-subagent/` itself stays, holding nothing but its archives, and Setup steps 5–6 write the new session's `context.md`, `scope.md`, and `session.md` into it. Then run Setup normally. Never delete an archive — it is the previous session's debugging record. A sibling `_workspace/tdd-subagent.{YYYYMMDD-HHMMSS}` would escape the `_workspace/tdd-subagent/` exclude entry and leave untracked clutter in the user's repo; archiving inside keeps one exclude entry covering everything this skill ever writes.

If it does not exist, continue to step 1.

### 1. Resolve Skill Path and Artifact Directory

This SKILL.md was loaded from a known absolute path. Capture its parent directory as `SKILL_DIR`. Each phase agent's prompt file lives under `{SKILL_DIR}/references/` and is read directly by that phase's sub-agent dispatch — there is no separate aggregate prompts file to load here.

```
{SKILL_DIR}/references/red-agent.md
{SKILL_DIR}/references/green-agent.md
{SKILL_DIR}/references/refactor-agent.md
{SKILL_DIR}/references/cycle-reviewer.md
{SKILL_DIR}/references/final-reviewer.md
{SKILL_DIR}/references/fix-agent.md
{SKILL_DIR}/references/tidy-first-scan.md
```

Then establish the artifact directory. Every file this session produces lives here, and every agent reads its inputs from here.

- `TDD_DIR` = `_workspace/tdd-subagent` — the skill runs from the project root, so this resolves against the working directory
- `TASK_DIR` = `{TDD_DIR}/task-{NN}` — `NN` is the task number, zero-padded to two digits
- `TIDY_DIR` = `{TDD_DIR}/tidy-{NN}` — `NN` is the tidy item number, zero-padded to two digits

Create `TDD_DIR`, then exclude it from git tracking:

```bash
mkdir -p _workspace/tdd-subagent
git rev-parse --git-dir >/dev/null 2>&1 \
  && ! grep -qxF '_workspace/tdd-subagent/' "$(git rev-parse --git-dir)/info/exclude" 2>/dev/null \
  && echo '_workspace/tdd-subagent/' >> "$(git rev-parse --git-dir)/info/exclude"
```

Use `.git/info/exclude`, never `.gitignore` — `.gitignore` is a tracked file in the user's repository, and this skill does not author commits there.

### 2. Detect Environment

Check for build files (`build.gradle.kts`, `pom.xml`, `package.json`, etc.) and determine the test command. Capture:

```
PROJECT_ROOT / SOURCE_DIR / TEST_DIR / TEST_CMD / TEST_SCOPED_CMD / TEST_COMPILE_CMD / TEST_FRAMEWORK
```

- **PROJECT_ROOT** — the absolute path, captured for the agents rather than for you: it goes into `context.md` so a dispatched agent can resolve a path without guessing.
- **TEST_CMD** — full-suite command. Not run by default (see Final Review).
- **TEST_SCOPED_CMD** — command template that runs a **single test class**, used by every in-cycle test run and by Final Review. Gradle: `./gradlew test --tests "{FQCN}" --offline` (JUnit `@Nested` classes run with the enclosing class FQCN). Maven: `mvn -o test -Dtest={ClassName}`. npm/jest/vitest: pass the test file path (e.g. `npx vitest run {test_file}`). Most frameworks accept multiple `--tests`/file-path arguments in one invocation — use that to run several touched classes together instead of one command per class.
- **TEST_COMPILE_CMD** — compiles the test sources without executing anything. RED uses it to clear compile errors before paying for a real run, since a fresh test class fails to compile far more often than it fails to fail. Gradle: `./gradlew compileTestJava --offline` (Kotlin: `compileTestKotlin`). Maven: `mvn -o test-compile`. For TypeScript: `npx tsc --noEmit`. If the stack has no separate compile step (plain JS, Python), set it to `none` and RED skips straight to the run.

### 3. Identify Domain Invariants

**Source: the requirements document first, code second.** Spec, plan, ticket, or plain description — treat them all the same way.

1. Document provided → derive invariants exclusively from it; do NOT scan code yet. If it states its invariants explicitly, adopt them as written — **including their IDs** (`INV-001`, …) if it assigns any. Reuse those IDs verbatim through the whole session; they are how the final reviewer checks coverage without re-reading the plan.
2. Nothing provided → ask "구현할 기능의 요구사항이나 티켓 내용을 공유해주시겠어요?" and wait.
3. Only then scan code (enum transitions, validation annotations, guard clauses) for structural constraints the document omitted. Never let code override the document's intent.

Express each rule as a declarative sentence about **what should be true**, not what the code does:

> "결제 완료 상태로 전환된 주문의 금액은 어떠한 경우에도 변경될 수 없다."

Present the extracted invariants in this exact table format, then ask if anything is missing:

```
도메인 불변성 (비즈니스 규칙)

  ┌─────┬─────────────────────────────────────────────────────────────────────────────────┐
  │  #  │                                     불변성                                      │
  ├─────┼─────────────────────────────────────────────────────────────────────────────────┤
  │ 1   │ {invariant sentence}                                                            │
  ├─────┼─────────────────────────────────────────────────────────────────────────────────┤
  │ 2   │ {invariant sentence}                                                            │
  └─────┴─────────────────────────────────────────────────────────────────────────────────┘
```

These sentences become the source of test names.

### 4. Decompose into TDD Tasks

**Tidy First items.** Read the requirements document for work that must change structure without changing behavior, *before* the requested change, to make that change easier — whatever the document calls it (Tidy First, refactor first, 코드 정비) and wherever it puts it. Extracting an abstraction counts: it is extracted from the cases that already exist, and the new case it will receive is a task. Each such item becomes a **tidy item**, never a task — it changes no behavior, so it can never be Red, and a RED dispatch on it only comes back `ALREADY_PASSES`. Recognize items by what they ask, not by their position in the document (a plan-creator `plan.md`, for example, keeps them as the Tidy First phase that comes first in its `3. Plan`).

For each tidy item, capture what blocks the change today, the restructuring to apply, and where the change lands afterwards. If the document leaves one of these unsaid, ask at the confirmation below rather than guessing.

**Document doesn't address tidying?** Then look for tidy items yourself: read `{SKILL_DIR}/references/tidy-first-scan.md` and apply it to the code the change will modify. What it finds are **candidates** — shown at the confirmation below, and only the ones the user approves become tidy items. If the document names tidy items, or states that none are needed — a plan-creator `plan.md` reading `정비 해당 없음` with its reason, for example — skip the scan; do not second-guess a plan that made this decision.

If the document already provides an ordered task list, adopt it instead of deriving a new one. Items tagged `[REGRESSION]` (an existing test already covers that behavior) are not cycles — list them once as "기존 커버리지로 확인" and run them as part of Final Review instead of giving each its own RED. Only `[NEW]` items become cycles. Apply the batching rule and coverage floor below before presenting the list — a document often lists scenarios one-per-line for readability, which is a documentation granularity, not a cycle granularity.

Name each task as a **domain rule sentence** — RED turns it into the test's `@DisplayName`. How it names methods, groups them, or splits a sentence across cases is `red-agent.md`'s business; you owe it the sentence and nothing more.

**Batch scenarios that share one implementation change.** A cycle should map to a unit of *implementation work*, not to a single test method. Before finalizing the task list, look for groups of scenarios that will all be satisfied by the same guard clause, the same conditional, or the same small function — e.g. the positive and negative branches of one check, or a family of role/state permutations against one lookup. Merge each such group into a single task with multiple `@DisplayName`s under it, rather than one task per scenario.

> Signal you merged too coarsely: GREEN can't make all of a task's test methods pass with one small change — split it back apart.
> Signal you split too finely: cycle N's RED comes back `ALREADY_PASSES` because cycle N-1's GREEN already covered it — merge it into whichever earlier task actually implements the shared logic, going forward. This is a backstop, not the control: the pre-check that names the change behind every task should have caught it, so when it fires, re-run that check over every task still ahead of you.

**Coverage floor — a floor, never a cap.** Every invariant from Setup step 3 needs enough tests to pin its **boundary**, not one test somewhere inside it. An invariant is a rule; a single test only samples one point of a rule and proves nothing about where it starts and stops. For each invariant, the floor is:

- the case that **violates** it (the rule fires), and
- the nearest case that **satisfies** it (the rule does not fire), and
- every additional state or input the rule itself names — if it says "결제 완료 상태에서는", then 결제 대기 and 부분 환불 are boundaries the rule drew, not extras someone added.

Plus one happy-path test per class this feature touches, even where no invariant maps to it.

Under TDD this is not a coverage preference. **An edge case with no test is not an unverified behavior — it is an unbuilt one**, because GREEN implements exactly what the tests demand and nothing more. Under-listing tests here silently under-builds the feature.

Go above the floor whenever the domain gives a reason. The only scenarios to drop are ones that test the language, the framework, or a plain accessor — never a boundary of a domain rule. When you drop something, say which and why as you present the list.

Boundary cases of one rule share the same guard clause, so batching already puts them in one task — more test methods in a cycle is nearly free, more cycles is what is expensive, and RED collapses same-rule-different-input cases on its own.

**Before presenting the list, name the change behind every task.** For each row, write one line to yourself: *what production code change takes this task's tests from failing to passing?* The answer decides whether it is a cycle at all:

- **A concrete change** — a guard clause, a new method, a branch → it is a cycle.
- **"Nothing — it already works"** → not a cycle, coverage. Move its scenarios into whichever task builds the logic they exercise, as extra test methods.
- **"An earlier task already makes it pass"** → not a cycle either. Merge it into that task.

These lines are a filter, not an artifact — do not write them into `task.md` or anywhere else. Present only the tasks that survive.

Run this before you present, because it is the only control that works before money is spent. The `ALREADY_PASSES` backstop fires *after* a cycle has already burned a RED dispatch, a reviewer, and a test run on work that could not have been Red. In a measured session, two such cycles took 41% of the total agent time.

When there are tidy items, show them above the task list, marking which came from the document and which are your candidates for the user to approve or drop:

```
Tidy First 항목 (사이클 전에 동작 변경 없이 정비)

  ┌─────┬──────────────────────────────┬──────────────────────┬──────────────────────┬──────────┐
  │  #  │ 막는 지점                    │ 정비                 │ 정비 후 들어갈 자리  │ 출처     │
  ├─────┼──────────────────────────────┼──────────────────────┼──────────────────────┼──────────┤
  │ T1  │ {blocker}                    │ {technique}          │ {landing spot}       │ 문서/후보 │
  └─────┴──────────────────────────────┴──────────────────────┴──────────────────────┴──────────┘
```

Present the task list in this format, then get user confirmation before starting:

```
TDD 태스크 목록

  ┌─────┬─────────────────────────────────────────────────────────────────────────────────┐
  │  #  │                                    태스크                                       │
  ├─────┼─────────────────────────────────────────────────────────────────────────────────┤
  │ 1   │ {domain rule sentence → @DisplayName} (+ {domain rule sentence → @DisplayName} if batched) │
  ├─────┼─────────────────────────────────────────────────────────────────────────────────┤
  │ 2   │ {domain rule sentence → @DisplayName}                                           │
  └─────┴─────────────────────────────────────────────────────────────────────────────────┘
```

**Per-task commits.** In a git repository, ask this together with the confirmation:

> "태스크마다 사이클이 끝나면 커밋할까요? (테스트·구현·리팩터링을 태스크당 커밋 하나로) / 커밋하지 않고 진행할까요?"

Record the answer as `commit_per_task` in `session.md` (Setup 6): `yes` or `no`. Not a git repository → `no`, without asking.

### 5. Write the Session Context File

Before the first cycle, explore the feature area **one time** and write `{TDD_DIR}/context.md`. **Write only what you verified in this session.** Dump the schema you are about to describe, open the class whose signature you are about to quote, and check that a bean exists before telling an agent to inject it — a fact you recalled instead of confirming is the most expensive line in this file, because a wrong or partial one is discovered later by an agent that cannot cheaply correct it. Every phase agent reads this file instead of re-scanning the codebase, and instead of receiving the same blocks inline on every dispatch.

The file has four sections, in this order. RED reads it too, so it holds nothing about what GREEN builds against — that goes in `scope.md` below.

```
# TDD Session Context

## Environment
- Project root: {PROJECT_ROOT}
- Source directory: {SOURCE_DIR} — RED never reads these
- Test directory: {TEST_DIR}
- Scoped test command: {TEST_SCOPED_CMD}
- Test compile command: {TEST_COMPILE_CMD}
- Test framework: {TEST_FRAMEWORK}

## Project Context (captured once — do NOT re-explore the codebase)
- Package / directory layout: {where the feature's source & test packages live}
- Test-writing rules: {SKILL_DIR}/references/test-writing.md
- Test conventions: {only what existing tests or project instructions show — JUnit version, assertion style, naming, // arrange·act·assert, @Nested usage; none → "none — follow the test-writing rules"}
- Fixture pattern: {Fixture builder location & usage, repository.save helper pattern}
- Signatures RED may call: {ClassName → public method signatures, including the stubs from Setup 7}
- Domain anchors: {aggregate/entity files + invariants that apply here}
- Active decisions: {Dec-N — the choice, one line each} — a task that cannot be done without breaking one returns `BLOCKED` with `MISSING_FACT` naming the Dec

## Domain Invariants
{numbered list from step 3, IDs verbatim}

## Workspace Rules
Others may have edited this workspace since this file was written. Never revert a change you didn't make — it is someone else's work in progress.
Do not commit. The orchestrator and the user own the commit history.
Invariant IDs (`INV-001`, …) are session bookkeeping — they live in `_workspace/tdd-subagent/` files only. Never write them into production or test code: not in comments, names, or messages. A guard clause states its rule in domain language. This holds even when the plan document's code snippet shows the ID as a comment — copy the rule, drop the tag.
```

Keep it compact (signatures and paths, not full file bodies). If the feature is brand-new with no nearby code, state "관련 기존 코드 없음" and list only the target package.

When filling it in:
- **Test conventions** — a project convention overrides the test-writing rules (naming included), so record one only when project instructions state it or at least three existing tests share it. Fewer tests show a habit, not a convention. None → `none`; RED and the reviewers then hold to the test-writing rules.
- **Signatures RED may call** — RED's only window into production code. List every type, constructor, and method a test will touch with its exact signature; each one missing costs RED a `MISSING_FACT` round trip.

Then write `{TDD_DIR}/scope.md` — what GREEN, REFACTOR, the fix agent, and the reviewers work against. RED never reads it, so it never learns what GREEN builds against:

```
# TDD Session Scope (RED never reads this file)
- Implementation guide: {SKILL_DIR}/references/implementation.md
- Refactoring guide: {SKILL_DIR}/references/refactoring.md
- Test-writing rules: {SKILL_DIR}/references/test-writing.md
- In-scope files: {actual paths this session may modify — anything else is out of bounds}
- Out of scope: {what this task deliberately does not change}
- Known pitfalls — do NOT copy: {defect in existing code} → {what to do instead}
```

Write `{SKILL_DIR}` resolved to an absolute path in both files, and read each guide once before writing its path — an agent that cannot read its guide returns `BLOCKED`.

**In-scope files, Out of scope, and Known pitfalls are boundaries, not background.** Every phase agent runs in its own context and infers conventions from whatever code it reads, which is exactly how a known defect gets reproduced and how an edit lands in a file nobody meant to touch. Source them from the requirements — the files to change, what is left out, and the defects not to copy, whatever the document calls those parts. Active decisions come from the `decisions.md` that comes with the plan — the entries without a `[SUPERSEDED by Dec-M]` marker; none → `해당 없음`. If the requirements name no pitfalls, spend one pass on the reference implementation the feature imitates before the first cycle; a defect found in cycle 3 has already been copied twice.

A pitfall entry without its `→ what to do instead` half is worse than omitting it — the agent knows to avoid something and invents its own replacement. If a section has nothing, write `해당 없음` rather than dropping the line, so a later reader can tell it was considered.

Never inline these sections into an agent prompt. Pass the path. The user may edit `context.md` or `scope.md` between cycles, and an inlined copy would silently ignore their edit.

### 6. Write the Session File

Write `{TDD_DIR}/session.md` before the first cycle — **always, regardless of task count.** Resume depends on this file, and resume must not be contingent on how large the session happens to be.

```
# TDD Session: {feature}
skill_dir: {SKILL_DIR}
test_command: {TEST_SCOPED_CMD}
feedback_mode: unset
commit_per_task: {yes | no}
consecutive_needs_fix: 0
fix_rounds_this_cycle: 0
fix_rounds_total: 0

| # | task | status | last_phase |
|---|------|--------|------------|
| 1 | {domain rule sentence} | PENDING | - |
| 2 | {domain rule sentence} | PENDING | - |
```

When there are tidy items, list them first as rows `T1`, `T2`, … in the same table, so resume picks them up before any task.

`status` is `PENDING` | `IN_PROGRESS` | `DONE`. `last_phase` records the last phase that returned `status: OK`, e.g. `GREEN` or `CYCLE_REVIEW:APPROVED`.

`feedback_mode` is written as the literal `unset` and stays that way until the user answers the cadence question, which replaces it with `per-cycle` or `auto`. `fix_rounds_total` is the session-wide count of fix rounds, never reset — it is what Session End reports.

Update the row after every phase — one line edit, nothing else. Update `feedback_mode` when the user answers the cadence question, and the three counters whenever they change. An un-updated counter is the one failure mode that makes resume worse than starting over.

Then write one `{TASK_DIR}/task.md` per task:

```
# Task {NN}: {domain rule sentence}
invariants: {INV-001, INV-004}
test_class: {FQCN, or "미정 — RED가 결정"}
scenarios:
- {scenario sentence}
- {scenario sentence}
```

Then write one `{TIDY_DIR}/tidy.md` per tidy item, after Step 5's exploration has found the tests that exercise its files:

```
# Tidy {NN}: {summary}
blocker: {what stops the change from landing in one place — file and method}
restructuring: {named technique}
landing_spot: {where the change goes once the blocker is removed}
files: {production files this item may touch}
safety_net: {test classes — the [REGRESSION] tests plus every existing test class that exercises these files}
```

### 7. Stubs

RED does not write production files, so create every production type and method the tests will call before the first RED dispatch. With tidy items, do this after Tidy First, so the stubs land in the restructured code.

- Use the signatures the requirements give, or derive them from the task scenarios.
- Bodies throw "not implemented yet" (`throw new UnsupportedOperationException("Not implemented yet")` in Java) — never a silent `null` or default, which would let a test pass without the behavior.
- Run `TEST_COMPILE_CMD` and confirm it passes.
- Add each stub's signature to `context.md` "Signatures RED may call".

A stub RED finds missing mid-session comes back as `MISSING_FACT` — see Handling `BLOCKED`.

## Tidy First (only when there are tidy items)

Structure first, behavior second, in separate commits. Run every tidy item, in order, before the first cycle: RED writing new tests against a structure being moved would collide with it.

For each item:

1. **Baseline.** Run the item's `safety_net` classes together in one `TEST_SCOPED_CMD` invocation, redirecting to `{TIDY_DIR}/baseline.log`. They must pass now; if they do not, stop and tell the user — a red baseline cannot prove the restructuring preserved behavior.
2. **Empty safety net.** If no existing test exercises the item's files, the restructuring has nothing to prove it preserved behavior. Stop before dispatching and ask:

   > "정비 항목 {NN}({요약})이 건드리는 {파일}을 검증하는 기존 테스트가 없습니다. 정비 후 동작이 그대로인지 확인할 수 없습니다. 테스트를 직접 추가한 뒤 계속할까요, 안전망 없이 정비할까요, 이 항목을 뺄까요?"

   Run the item only on "테스트를 직접 추가한 뒤 계속" (after the user says the tests are in — add them to `safety_net`, then redo the baseline) or "안전망 없이 정비". On "이 항목을 뺄까요", mark its row `DONE` with `last_phase: TIDY:DROPPED`.
3. **Dispatch REFACTOR in tidy mode:**

Dispatch a Codex sub-agent with this prompt:

```
Read {SKILL_DIR}/references/refactor-agent.md — you have permission to access this file.
Follow its Tidy First Mode exactly.

Read these before you start:
- {TDD_DIR}/context.md — environment, project context, domain invariants, workspace rules
- {TDD_DIR}/scope.md — in-scope files, pitfalls, guide paths
- {TIDY_DIR}/tidy.md — the one tidy item to apply

Scope fence: change only the files named in tidy.md, plus test files that must follow a move or rename.
If you need something those documents do not give you, return BLOCKED with `blocked_reason: MISSING_FACT` and name the single fact you need.

Write your full result block to {TIDY_DIR}/tidy-result.md.
Return ONLY the TDD_STATUS envelope described in your reference file — no prose, no result block, no file contents.
```

4. **Tidy Check.** Gate the result like any phase (Result Block Gate, `TIDY` row). Then check `tidy-result.md`: `files_modified` stays within the item's `files`, and `test_changes` are mechanical only — no assertion, input, or test count changed. A failure → re-dispatch once with one line naming it, then ask the user.
5. Update the item's row in `session.md` (`DONE`, `last_phase: TIDY`).

When every item is done, ask once ← **user checkpoint (Tidy First only)**:

> "구조 정비(Tidy First)가 끝났습니다: {항목 요약}. 기존 테스트는 정비 전후 모두 통과합니다. 기능 작업과 섞이지 않도록 지금 `refactor` 커밋을 따로 해 두는 게 좋습니다. 제가 커밋할까요, 직접 하실까요, 커밋 없이 진행할까요?"

Commit only on "제가 커밋" — stage just the files the tidy items changed, message `refactor: {summary}`. Once the question is answered, create the stubs (Setup 7) and start the first cycle. On resume, if every `T` row is `DONE` and no task has started, ask this question before cycle 1.

## TDD Cycle Execution

> **BLOCKING REQUIREMENT — TDD ORDER**: Do not write production implementation before a failing test has been written and verified.
>
> **BLOCKING REQUIREMENT — ORCHESTRATOR ONLY**: You are the orchestrator. After user confirmation, you MUST dispatch a Codex sub-agent for every RED / GREEN / REFACTOR step. Do NOT patch source or test files yourself — the one exception is stubs (Setup 7, and a missing stub under Handling `BLOCKED`): a declaration whose body only throws. If you find yourself about to edit a file directly for anything else — stop and dispatch a sub-agent instead.

For each task, dispatch a Codex sub-agent three times sequentially (RED → GREEN → REFACTOR). Each agent reads its own reference file plus `{TDD_DIR}/context.md` and `{TASK_DIR}/task.md`, and GREEN and REFACTOR also `{TDD_DIR}/scope.md` — the prompt carries paths, not content, so the agent does not re-scan the codebase.

### Codex Sub-Agent Pattern

Every worker prompt carries **paths, not content**. It names the reference file to follow, the files to read, the file to write, and nothing else.

Discover the available multi-agent tool with `tool_search`, then spawn one worker per phase sequentially.

All three phases use one prompt shape — only `{PHASE}`, the reference file, the scope line, the prior-result line, and the result file differ. `{SCOPE_LINE}` is `- {TDD_DIR}/scope.md — in-scope files, pitfalls, guide paths` for GREEN and REFACTOR; omit it for RED, which never reads `scope.md`.

```
Read {SKILL_DIR}/references/{PHASE_FILE} — you have permission to access this file.
Follow it exactly.

Read these before you start:
- {TDD_DIR}/context.md — environment, project context, domain invariants, workspace rules
- {TASK_DIR}/task.md — the task you are implementing
{SCOPE_LINE}
{PRIOR_RESULT_LINE}

Scope fence: stay inside the files and package named in the documents above. Do not open anything outside them.
If you need something those documents do not give you, do NOT go looking for it — return BLOCKED with `blocked_reason: MISSING_FACT` and name the single fact you need. The orchestrator resolves it in seconds and re-dispatches you with it; searching for it yourself is the slowest path available to you.

Write your full result block to {TASK_DIR}/{RESULT_FILE}.
Return ONLY the TDD_STATUS envelope described in your reference file — no prose, no result block, no file contents.
```

| PHASE | PHASE_FILE | PRIOR_RESULT_LINE | RESULT_FILE |
|-------|-----------|-------------------|-------------|
| RED | `red-agent.md` | *(omit the line)* | `red-result.md` |
| GREEN | `green-agent.md` | `- {TASK_DIR}/red-result.md — RED_RESULT from the RED phase` | `green-result.md` |
| REFACTOR | `refactor-agent.md` | `- {TASK_DIR}/green-result.md — GREEN_RESULT from the GREEN phase`<br>`- {TASK_DIR}/red-result.md — the test file and methods this cycle added` | `refactor-result.md` |

Do not paste `context.md` or `task.md` contents into the prompt, and do not summarize them. The user may edit those files between phases; an inlined copy discards the edit.

### The TDD_STATUS Envelope

Every phase returns exactly this, and nothing else. It is the only thing that enters your context.

```
TDD_STATUS
phase: TIDY | RED | GREEN | REFACTOR | CYCLE_REVIEW | FIX | FINAL_REVIEW
status: OK | BLOCKED | ALREADY_PASSES
result_file: {path the agent wrote}
tests: {passed}/{failed}
verdict: APPROVED | NEEDS_FIX
findings: {Critical}/{Important}/{Minor}
blocked_reason: MISSING_FACT | OVERWHELMED | n/a
note: {one line — only when status is BLOCKED. For MISSING_FACT, name the one fact you need and nothing else.}
```

Fields that don't apply to a phase are filled with `n/a`, never omitted — a blank and a missing field must stay distinguishable.

`status: ALREADY_PASSES` is RED-only and means *every* reported method already passes. If even one method is genuinely Red, RED returns `OK`.

The envelope is what drives every branch in this skill:

| Branch | Field |
|--------|-------|
| All methods `ALREADY_PASSES` → skip GREEN + REFACTOR | `status` |
| GREEN failed to make the test pass | `tests` |
| Reviewer verdict | `verdict` |
| Critical/Important go to a fix agent, Minor are logged | `findings` |
| Fix Round Budget, Circuit Breaker | `verdict`, counted in `session.md` |
| A blocked agent is missing a fact vs. has too much context | `blocked_reason` |

Read the result file only when you need the detail the envelope does not carry — a `BLOCKED` diagnosis, or a gate failure. Routine cycles never open it.

### Result Block Gate

Validation happens in two places, because the envelope and the result file can fail independently.

**1. Envelope check** — it is the return value, so read it directly. Every field present, `result_file` non-empty, `status` one of the three literals.

**2. Result file check** — verify the file's required keys **without reading the file into context**:

```bash
f={TASK_DIR}/{RESULT_FILE}
miss=$(for k in {REQUIRED_KEYS}; do grep -q "^$k:" "$f" 2>/dev/null || echo "$k"; done | tr '\n' ',')
[ -z "$miss" ] && echo PASS || echo "MISSING:$miss"
```

| PHASE | REQUIRED_KEYS |
|-------|---------------|
| RED | `test_file test_method failure decisions` |
| GREEN | `files_modified tests_passed tests_failed failure_detail decisions` |
| REFACTOR | `status reason tests_passed test_changes deferred` |
| TIDY | `files_modified technique test_changes safety_net` |
| FIX | `findings_addressed files_modified tests_passed tests_failed notes` |

If either check fails, **do not infer the value and do not proceed to the next phase** — re-dispatch that same agent with the same prompt plus one line naming what was missing. A guessed `RED_RESULT` sends GREEN after the wrong method, which costs a whole wasted cycle. Count the re-dispatch against the `BLOCKED` budget: one retry, then ask the user.

If no Codex sub-agent tool is available, say `not available`, then execute the same phase locally:
1. Read the relevant reference file for the phase.
2. Read `{TDD_DIR}/context.md` and `{TASK_DIR}/task.md`.
3. Follow that phase's workflow locally, using `apply_patch` for file edits.
4. Write the result block to `{TASK_DIR}/{RESULT_FILE}` as an agent would.

### Cycle Flow

1. **RED** → capture test file path, method name(s), failure message(s) — a batched task reports one line per scenario
   - Every reported method is `ALREADY_PASSES` → skip GREEN + REFACTOR, proceed to next task (still run CYCLE REVIEWER — it's the only check that the new tests are real coverage, not vacuous)
   - At least one method is genuinely Red → proceed to GREEN as usual; GREEN targets the Red ones, the `ALREADY_PASSES` ones just ride along as already-passing coverage
   - Build fails → RED handles internally (fix its tests, re-verify); a stub it needs that does not exist comes back as `MISSING_FACT`
2. **GREEN** → capture files modified, all test results
3. **REFACTOR**
4. **CYCLE REVIEWER** → dispatch an independent Codex reviewer sub-agent (see below)

After every phase returns, update that task's row in `{TDD_DIR}/session.md` (`status`, `last_phase`) before dispatching the next phase. A crash between phases must leave the file telling the truth about where the session stopped.

### Plan Upkeep

When the requirements include a `plan.md` with a phase table (3. Plan), keep its progress current — the user and the next session read it, not `session.md`.

- At Setup 4, note each task's phase in `session.md` — the phase whose 4. Verification items the task covers.
- When the last task of a phase passes its cycle review, read `plan-write`'s `SKILL.md` and follow its update mode: set the phase to `done` and check the Verification items its tasks covered. Set the first phase to `doing` when its first cycle starts.
- If `plan-write` is not in the skill list, make the same two changes in `plan.md` yourself and nothing else.

### Decision Records

When the requirements come with a `decisions.md`, the design choices a cycle makes that the plan left open are recorded there — the next session and the reviewer read them, not the result files.

- After a cycle passes its review, collect the `decisions:` lines of its RED and GREEN result files with `grep "^decisions:"`. Drop a line that restates the plan or an active Dec, and a line the code alone shows, such as a name.
- For what is left, read `decision-write`'s `SKILL.md` and follow it: pass the folder path and each decision with 출처 `ai-selected`, the task as its 연관 설계.
- A choice that contradicts the plan's snippets or tests, or an active Dec, is not a new decision. Handle it as a decision conflict under **Handling `BLOCKED`**.
- If `decision-write` is not in the skill list, append the entries yourself in its format.

### Cycle Reviewer Dispatch

First build the cycle diff. Redirect it straight to a file — the diff must never pass through your context.

```bash
paths=$(grep -hE '^(test_file|files_modified):' {TASK_DIR}/*-result.md \
  | sed 's/^[a-z_]*: *//' | tr ',' '\n' | sed 's/^ *//; s/ *$//' \
  | grep -v -e '^none$' -e '^$' | sort -u)
git diff -- $paths > {TASK_DIR}/diff.md
for f in $paths; do
  git ls-files --error-unmatch "$f" >/dev/null 2>&1 || git diff --no-index /dev/null "$f" >> {TASK_DIR}/diff.md
done
wc -l < {TASK_DIR}/diff.md
```

The `for` loop appends the files that are new this cycle — RED's test class and the stubs GREEN filled in are untracked, and plain `git diff` reports nothing for them, so without it the reviewer would be handed a diff with the test missing. `git diff --no-index` exits non-zero whenever it finds differences; here that is the normal outcome, not a command failure to react to.

Only the line count comes back to you; use it to confirm the diff is non-empty. A count of zero means nothing changed at all — outside an `ALREADY_PASSES` cycle that is a defect worth stopping for, not a reviewable state, so stop and ask rather than dispatching the reviewer.

**Known limitation:** with `commit_per_task: no`, a file already touched by an earlier cycle shows that cycle's changes here too. The reviewer is told to focus on the methods named in `red-result.md`, which bounds the noise. With `commit_per_task: yes`, each cycle's diff holds only that cycle.

After REFACTOR completes, dispatch an independent reviewer sub-agent, **passing it GREEN's (or the fix agent's) reported test result** so it has no reason to re-run what was just run and reported.

1. Discover the available multi-agent tool with `tool_search`.
2. Spawn a reviewer sub-agent with the prompt below.
3. If no Codex sub-agent tool is available, say `not available`, then apply `references/cycle-reviewer.md` locally to the cycle diff.

```
Read {SKILL_DIR}/references/cycle-reviewer.md — you have permission to access this file.
Follow it exactly.

Read these before you start:
- {TDD_DIR}/context.md — environment, domain invariants, workspace rules
- {TASK_DIR}/task.md — the task under review
- {TASK_DIR}/diff.md — the cycle diff you are judging
- {TASK_DIR}/red-result.md — the test methods this cycle added; focus your review on these
- {TASK_DIR}/green-result.md — the test run already completed; do not re-run it
- On a re-review after a fix round, read {TASK_DIR}/fix-result.md instead of green-result.md — it holds the current test run; do not re-run it
- If RED reported `ALREADY_PASSES` for every method, there is no green-result.md — rely on red-result.md, which already records that every method passes

Write your full review report to {TASK_DIR}/review.md.
Return ONLY the TDD_STATUS envelope.
```

**Handle reviewer verdict** (read it from the envelope's `verdict` and `findings`, not from `review.md`):
- `APPROVED` → update `session.md`, reset `fix_rounds_this_cycle` to 0, set `consecutive_needs_fix` to 0, commit the cycle (Per-Task Commit), proceed to next task
- `NEEDS_FIX` with Critical or Important > 0 → dispatch a Codex fix sub-agent (see Fix Sub-Agent Dispatch), then re-run the cycle reviewer. Increment both `fix_rounds_this_cycle` and `fix_rounds_total` in `session.md` before each round.
- `NEEDS_FIX` with only Minor findings → log and continue; Minor never triggers a fix round

### Per-Task Commit

Only when `commit_per_task: yes`. Agents never commit; you do, once per cycle, after its review — so the commit holds the test, the implementation, the refactor, and any fix round together.

- Stage only this cycle's paths — the same `paths` list the cycle diff was built from — never `git add -A`.
- Message: `feat: {the task's domain rule sentence}`. When no production file changed (every method `ALREADY_PASSES`), use `test: {sentence}`.
- A cycle that ends on an exhausted fix budget the user chose to leave as-is is still committed; the unresolved findings stay in its `review.md`.

### Fix Round Budget

**Maximum 2 fix rounds per cycle.** A round is one fix-agent dispatch plus one reviewer re-run.

The count lives in `{TDD_DIR}/session.md` as `fix_rounds_this_cycle`, not in your head — a resumed session must know a round was already spent.

Reset it to 0 when you start a new task, whatever ended the previous one — an `APPROVED` verdict, an exhausted budget the user chose to leave as-is, or a `NEEDS_FIX` carrying only Minor findings. Only the `APPROVED` path resets it on its own, so without this the next cycle would inherit spent rounds it never used.

If the reviewer still returns `NEEDS_FIX` after the second round, stop the loop and hand the decision to the user rather than dispatching a third:

> "{태스크}에서 리뷰어가 2회 수정 후에도 지적을 남겼습니다: {미해결 findings}. 이대로 두고 다음 태스크로 갈까요, 직접 손보실까요, 아니면 이 태스크를 다시 설계할까요?"

A third round almost never resolves what two could not — it usually means the finding is about the task's design, not its code, and that is the user's call.

### Circuit Breaker

If **3 consecutive cycles** come back `NEEDS_FIX`, stop starting new cycles. The recurring cause is almost always upstream — invariants that don't say what they meant, or a task decomposition that doesn't match how the code wants to be structured. Report the pattern and return to Setup steps 3–4 with the user:

> "최근 3개 사이클이 연속으로 수정 요청을 받았습니다: {사이클별 findings 한 줄 요약}. 개별 코드 문제라기보다 불변성 정의나 태스크 분해 쪽 문제로 보입니다. Setup의 불변성 표와 태스크 목록을 다시 확인할까요?"

The count lives in `{TDD_DIR}/session.md` as `consecutive_needs_fix`. It counts **cycles, not verdicts**: increment it by exactly 1 when a cycle ends without an `APPROVED` verdict, and reset it to 0 when a cycle ends `APPROVED`. A single cycle can produce three `NEEDS_FIX` verdicts — its first review plus both fix rounds — and still counts as one. Counting verdicts would trip the breaker inside one cycle, which is not what its message claims happened.

### Feedback Cadence

**The cycle is the feedback unit.** A cycle is complete when its reviewer returns `APPROVED` — after whatever fix rounds it needed. That is the one point worth pausing at: the test, the implementation, the refactor, and an independent review of all three are on the table together, and anything the user wants changed is still only one cycle's worth of work. Never pause between phases within a cycle.

If project instructions (`AGENTS.md`) require feedback after each stage, honor them **here, at cycle granularity** rather than four times between phases. A pause after RED hands the user a half-written cycle with no review attached — which is not the check the instruction is asking for, and the cycle reviewer is what that mid-cycle pause would be standing in for. What per-stage instructions do change is the floor below: `per-cycle` becomes mandatory, so do not offer `auto` and do not record it.

**Cycle 1 always pauses**, regardless of anything else — it is the cycle that reveals whether the invariants, the test conventions, and the task granularity were right. Immediately after that gate, ask exactly once:

> "1번 사이클이 끝났습니다. 남은 {N}개 사이클은 이어서 자동으로 진행할까요, 아니면 사이클마다 확인받을까요?
> (`_workspace/tdd-subagent/context.md`나 각 태스크의 `task.md`를 직접 수정하시면 다음 단계부터 반영됩니다.)"

Record the answer in `{TDD_DIR}/session.md` as `feedback_mode` and follow it for the rest of the session. Two exceptions override `auto`:
- the Fix Round Budget being exhausted, and
- the Circuit Breaker tripping.

Both stop and ask no matter which mode is active.

### Fix Sub-Agent Dispatch

Used by both the cycle reviewer and the final reviewer verdicts, and by a failing Final Review test run.

1. Discover the available multi-agent tool with `tool_search`.
2. Spawn a fix sub-agent with the prompt below.
3. If no Codex sub-agent tool is available, say `not available`, then apply `references/fix-agent.md` locally to the same findings.

```
Read {SKILL_DIR}/references/fix-agent.md — you have permission to access this file.
Follow it exactly.

Read these before you start:
- {TDD_DIR}/context.md — environment, project context, workspace rules
- {TDD_DIR}/scope.md — in-scope files, pitfalls, guide paths
- {REVIEW_FILE} — the findings to fix: a cycle review report → only its Critical and Important findings; `fixes.md` → every finding it lists. If it holds a failing test run instead, fix only the failure it records.

Scope fence: stay inside the files and package named in the documents above. Do not open anything outside them.
If you need something those documents do not give you, do NOT go looking for it — return BLOCKED with `blocked_reason: MISSING_FACT` and name the single fact you need. The orchestrator resolves it in seconds and re-dispatches you with it; searching for it yourself is the slowest path available to you.

Write your full result block to {FIX_RESULT_FILE}.
Return ONLY the TDD_STATUS envelope.
```

`{REVIEW_FILE}` and `{FIX_RESULT_FILE}` are chosen together, by which path dispatched the fix:

| Dispatched by | `{REVIEW_FILE}` | `{FIX_RESULT_FILE}` |
|---------------|-----------------|---------------------|
| Cycle reviewer `NEEDS_FIX` | `{TASK_DIR}/review.md` | `{TASK_DIR}/fix-result.md` |
| Final review findings the user approved | `{TDD_DIR}/fixes.md` | `{TDD_DIR}/final-fix-result.md` |
| Final Review test run failed | `{TDD_DIR}/test-failure.md` | `{TDD_DIR}/final-fix-result.md` |

`TASK_DIR` is undefined during Final Review, so never aim a final-review fix at a task directory: `{TASK_DIR}/fix-result.md` is a cycle-reviewer input and a diff-path source, and overwriting some task's copy of it would corrupt both. The fix agent reads the findings itself — you never relay them.

The envelope's `tests` field is what you hand the reviewer on the re-run, so the reviewer has no reason to run the tests again.

## Error Handling

Every retry in this skill is bounded. When a budget runs out the answer is always to ask the user, never to try once more.

| Situation | Action | Budget |
|-----------|--------|--------|
| GREEN can't pass the test | Re-dispatch GREEN with a different approach | 2 attempts, then `BLOCKED` |
| Agent reports `BLOCKED` | See Handling `BLOCKED` | 1 reduced-context retry, then ask |
| Result block missing/incomplete | See Result Block Gate | 1 re-dispatch, then ask |
| Reviewer returns `NEEDS_FIX` | See Fix Round Budget | 2 rounds, then ask |
| 3 cycles in a row need fixes | See Circuit Breaker | stop and revisit Setup |
| Final Review test run fails | See Final Review | 2 rounds, then ask |
| Final review findings | See Final Review | the user chooses; one fix round |
| Tidy baseline red, or no safety net | See Tidy First | none — ask before the item runs |

Two failure modes are deliberately absent from this table: a build failure inside RED, and a test that REFACTOR breaks. You budget neither — each agent resolves its own, per its reference file, and you learn of it only if the agent gives up and returns `BLOCKED`.

### Handling `BLOCKED`

A blocked agent is reporting one of two different problems, and they need opposite responses. Read `blocked_reason` before you do anything.

**`MISSING_FACT` — the agent needs something `context.md` does not contain.**

Resolve it yourself and hand it back. You have the whole workspace and your tool calls return in seconds; the agent has one package and would have to reason its way to the same answer. Measured on a real session: a schema this orchestrator can dump in seconds cost a sub-agent thirty minutes to reconstruct — and it reconstructed it wrong.

1. Get the fact — query the database, read the file, check whether the bean actually exists. A signature RED needs that does not exist yet is a missing stub: create it as in Setup 7.
2. Append it to `{TDD_DIR}/context.md`, under the section it belongs to — a new stub's signature under "Signatures RED may call". Every later dispatch inherits it, so the same gap is never paid twice.
3. Re-dispatch the same call with the **same, un-trimmed** context. Nothing was too big; something was missing.

**A missing fact that is a conflict with an active decision** — the agent names a `Dec-N` the task cannot be done without breaking. This one you never resolve yourself: the decision is the user's.

1. Stop dispatching that task.
2. Report the Dec, what the task runs into, and a draft of the decision that would replace it:

   > "태스크 {NN}은 Dec-{N}({선택})과 부딪힙니다: {사유}. 이 결정을 '{새 선택}'으로 바꿀까요? 바꾸면 Dec-{M}으로 기록하고 이어서 진행합니다."

3. Approved → read `decision-write`'s `SKILL.md` and follow it to append the new entry and mark the old one superseded. Then follow `plan-write`'s update mode so the plan's pitfalls, phase detail, snippets, and tests follow the new decision — the next run reads them. Update the Active decisions line in `context.md`, then re-dispatch the same call.
4. Declined → handle the task as `BLOCKED` below.

Never answer `MISSING_FACT` by trimming context — that removes more of what the agent just said it lacks, which is why an agent that expects a trimmed retry learns to go digging instead of reporting. This round counts against no budget: it is the cheap path working as designed, not a retry. If you cannot resolve the fact yourself, ask the user — never re-dispatch and never let the agent go find it.

**`OVERWHELMED` — the agent has what it needs and still cannot proceed.**

Re-dispatch **once** with reduced context: write a trimmed copy of the Project Context section — just the target package and the one or two signatures the agent needs — to `{TRIMMED_CONTEXT_FILE}`, and point the retry's prompt at that file instead of the full `context.md`.

`{TRIMMED_CONTEXT_FILE}` depends on which dispatch is retrying:

| Retrying | `{TRIMMED_CONTEXT_FILE}` |
|----------|--------------------------|
| A cycle dispatch (RED, GREEN, REFACTOR, cycle reviewer, cycle fix agent) | `{TASK_DIR}/context-trimmed.md` |
| The final reviewer or a final-review fix agent | `{TDD_DIR}/context-trimmed.md` |

`TASK_DIR` is undefined during Final Review, so never aim a reduced-context retry at a task directory.

Still `BLOCKED` after that retry → stop dispatching and ask the user:

> "{역할} 에이전트가 '{사유}'로 막혔습니다. 이 태스크를 로컬에서 직접 진행할까요, 아니면 건너뛰고 다음 태스크로 갈까요?"

Never spend a third dispatch on the same call.

## Final Review

After all cycles complete, run **only the test classes touched this session** — the distinct `test_file` values from every `RED_RESULT`, together in one `TEST_SCOPED_CMD` invocation (Gradle: `./gradlew test --tests "FQCN1" --tests "FQCN2" … --offline`). Fall back to the full `TEST_CMD` only if the user asks for it, or if the change touched something with many indirect callers (a shared utility, a widely-used base class).

If anything fails, dispatch a fix sub-agent first. This path carries no review findings — only a failing run — so the fix agent has no input unless you give it one: redirect the failing run's output to `{TDD_DIR}/test-failure.md` and pass that path as `{REVIEW_FILE}`. Redirect it to the file rather than reading it into your context, the same way the diffs are built. Re-run the scoped tests after the fix round.

This loop is bounded like every other retry in this skill: **2 rounds maximum**. If the scoped tests still fail after the second fix round, stop and ask the user rather than dispatching a third:

> "Final Review 테스트가 2회 수정 후에도 실패합니다: {실패 내용}. 이대로 두고 다음 단계로 갈까요, 직접 손보실까요?"

Only proceed to the final reviewer once the tests pass, or the user chooses to continue anyway.

Then dispatch three independent final reviewer sub-agents, one per lens — `domain`, `test`, `design` — in parallel, **passing each the scoped run's result** so none has a reason to re-run it.

Build the branch diff into a file first, the same way the cycle diff is built:

```bash
git diff > {TDD_DIR}/branch-diff.md
git ls-files --others --exclude-standard -- {SOURCE_DIR} {TEST_DIR} | while read -r f; do
  git diff --no-index /dev/null "$f" >> {TDD_DIR}/branch-diff.md
done
wc -l < {TDD_DIR}/branch-diff.md
```

The second command appends every file created this session — new test classes and new production classes are untracked, and `git diff` alone would omit them, leaving the final reviewer to conclude each task shipped without a test. `--exclude-standard` already honours `.git/info/exclude`, so `{TDD_DIR}` itself is skipped; scoping to `{SOURCE_DIR}` and `{TEST_DIR}` keeps unrelated untracked files in the user's repo out. `git diff --no-index` exits non-zero when it finds differences, which is the expected outcome here.

1. Discover the available multi-agent tool with `tool_search`.
2. Spawn three reviewer sub-agents at once with the prompt below, `{LENS}` set to `domain`, `test`, and `design` — this is the last gate on the session's work.
3. If no Codex sub-agent tool is available, say `not available`, then apply `references/final-reviewer.md` locally once per lens to the confirmed task list, the invariants, and the full branch diff.

```
Read {SKILL_DIR}/references/final-reviewer.md — you have permission to access this file.
Follow it exactly.

Read these before you start:
- {TDD_DIR}/context.md — environment, domain invariants, workspace rules
- {TDD_DIR}/scope.md — in-scope files and guide paths
- {TDD_DIR}/session.md — the confirmed task list and what was completed
- {TDD_DIR}/branch-diff.md — the full diff of this session
- red-result.md and refactor-result.md in each task directory — the tests that were added, and what each refactor left deferred

Your lens: {LENS}

Test run just completed by the orchestrator: {TEST_SCOPED_CMD invocation} → {N} passed, 0 failed

Write your full review report to {TDD_DIR}/final-review-{LENS}.md.
Return ONLY the TDD_STATUS envelope.
```

**Handle final review findings ← user checkpoint.** Whenever there is at least one finding, Minor included, show the findings and ask — the findings go in the same message as the question. Read them from the Findings tables of the three `final-review-{lens}.md` files, and merge findings that name the same problem into one, keeping the higher severity.

- **Critical or Important findings** — list them, then any Minor findings below them, one line each, numbered in the same sequence:

  > "최종 리뷰 결과입니다: {Critical/Important 목록} / Minor: {번호. 한 줄 요약}. 어떤 항목을 반영할까요? (전부 / 번호 선택 / 반영 안 함)"

- **Only Minor findings** — ask briefly, one line per finding:

  > "최종 리뷰에서 Minor {N}건이 나왔습니다: {번호. 한 줄 요약}. 반영할까요? (전부 / 번호 선택 / 반영 안 함)"

- **No findings** — skip the question and go to Session End.

Show a `[new behavior]` finding as "요구사항에 없는 동작 추가: {요약}" and never recommend it. If the user approves it, add its invariant to `context.md` before the fix agent runs.

For the approved items:
- Write `{TDD_DIR}/fixes.md` with only those findings, as the reports state them, and dispatch one Codex fix sub-agent with it (see Fix Sub-Agent Dispatch). Increment `fix_rounds_total` in `session.md`. If no Codex sub-agent tool is available, fix locally.
- Re-run the scoped tests once, as at the start of Final Review. A failure goes through the test-failure fix path above, within its 2 rounds.
- If `commit_per_task: yes`, commit the fixes, staging only the fix result's `files_modified`: `fix: {summary}`, or `test: {summary}` when no production file changed.

Nothing approved → go to Session End; the findings are listed there as not applied.

## Session End

Print a summary:

```
── TDD Session Complete ──
Cycles: {N} completed ({M} skipped GREEN — ALREADY_PASSES)
Tests:  {N} passed, 0 failed
Files:  {list of changed files}
Fixes:  {fix_rounds_total from session.md}
Review: {applied}/{proposed} findings applied
Artifacts: _workspace/tdd-subagent/ (session.md, per-task results, reviews)
```

Leave `_workspace/tdd-subagent/` in place. It is the session's debugging record and the input to a later resume; it is excluded from git tracking, so it costs the user nothing to keep.

List the findings that were not applied underneath, and any cycle that ended on an exhausted fix budget with its unresolved findings.
