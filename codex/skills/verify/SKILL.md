---
name: verify
description: >
  Verifies finished work before it is reported done or sent as a PR. Runs the repo's build
  and tests (GATE), has a fresh subagent that did not implement the change check the real
  behavior (VERIFY), runs local checklists through checklist reviewers, and reports each
  success criterion as 통과, 실패, or 미검증 with evidence. Reads the repo's own verify skill
  (.claude/skills/verify/) and checklists (~/.claude/devlife/checklists/,
  .claude/skills/verify/checklists/) when they exist. Use on "검증해줘", "확인해줘", "동작
  확인", "PR 전에 검증", "verify". Not for writing tests (test-writing) or reviewing someone
  else's PR.
---

# Verify

Prove the work does what was asked, with evidence a reader can check. This skill reports; it never fixes.

## Rules

- Check the real thing. A passing compile, a self-report, a cached result, or a truncated output (`tail -1`) is not evidence.
- 미검증 is never 통과. When a check could not run, say why and keep it 미검증.
- The verifier is a fresh subagent that did not implement the change. Never hand it the implementer's conclusion or an expected PASS.
- Never edit source or test files. Never commit or push.
- Running the build and tests is this skill's job: the user asked for it by calling this skill.

## 1. Scope

1. **Base and diff.** `git merge-base HEAD origin/HEAD` (fall back to `origin/main`, then `main`). Record the base, `HEAD` revision, and whether the tree is dirty. The diff is `base..HEAD` plus uncommitted changes.
2. **Success criteria.** In this order, take the first that exists:
   - the plan folder's `plan.md` (`docs/spec/{ticket}-{slug}/`): completion criteria and the Verification section;
   - the ticket or request the user gave in this session.
   If none exists, ask: "무엇이 되면 완료인지 한 줄로 알려 주세요."
3. Write each criterion as one observable statement, e.g. "만료 3일 전 쿠폰만 알림 대상이 된다".

## 2. GATE

Find the repo's commands, first match wins:

1. the repo verify skill `.claude/skills/verify/SKILL.md` (its gate or Launch section);
2. `CLAUDE.md` / `AGENTS.md` of the repo;
3. the build tool: `./gradlew build` (or `test`), `mvn -o verify`, `package.json` scripts (`build`, `test`, `lint`), `Makefile` targets, `pyproject.toml` test runner.

Run build, test, and lint when they exist. Record for each: command, exit code, and the failing lines (not only the last line). A failing GATE does not stop the skill: VERIFY and checklists still run, and the report lists the GATE failure first.

## 3. VERIFY

Discover the available multi-agent tool with `tool_search` and spawn one fresh worker. If no sub-agent tool is available, say `not available`, run the check yourself in a separate pass, and mark the report "독립 검증 아님".

The worker prompt carries only: the request, the success criteria, the base and `HEAD` revisions, the diff command, the GATE commands and their raw results, and the repo verify skill path if one exists. Then:

```text
요구사항과 실제 변경, 원시 실행 근거를 기준으로 독립 검증하세요.
구현자의 성공 판정은 없습니다. 결론을 스스로 내리세요.
저장소에 .claude/skills/verify/SKILL.md가 있으면 그 방법으로 앱을 띄우고 실제 동작을 확인하세요. 없으면 run 스킬이나, 할 수 있는 가장 좁은 실제 확인(엔드포인트 호출, CLI 실행, DB 조회)을 하세요.
조건마다, 그 조건이 틀렸다면 드러날 관찰이나 반례를 하나 골라 확인하세요.
소스와 테스트 파일은 고치지 마세요. 직접 띄운 프로세스만 정리하고 근거는 남기세요.
조건마다 다음을 돌려주세요: 조건 / 한 확인(명령·요청) / 관찰 결과 / 판정(통과·실패·미검증) / 미검증이면 이유.
직접 확인한 사실과 전달받은 주장을 나누세요. 실행 권한이나 도구가 없으면 통과로 바꾸지 말고 그 한계를 쓰세요.
```

When the verifier's result conflicts with GATE, do not vote. Find the smallest check that tells the two apart and run it, or report both with the difference.

## 4. Checklists

Collect checklist files:

- `~/.claude/devlife/checklists/*.md` (company-wide, personal machine)
- `.claude/skills/verify/checklists/*.md` (this repo)

For each file, spawn one worker, in parallel, whose prompt is `references/checklist-reviewer.md` followed by:

```
checklist: <path>
diff: git diff <base>..HEAD (and uncommitted changes)
output: <scratch dir>/checklist-<name>.md
```

If no sub-agent tool is available, follow `references/checklist-reviewer.md` yourself for each file.

Read each output file. When no checklist file exists, the report says "체크리스트 없음".

## 5. Report

Answer in this order, 합쇼체:

```
**판정** 통과 N · 실패 N · 미검증 N  (revision <short sha>, dirty 여부)

**GATE**
- `<command>` → exit <code> (실패 줄 요약)

**조건별 결과**
| 조건 | 확인 | 관찰 | 판정 |
|---|---|---|---|

**체크리스트**
- <checklist>: 위반 N — <file:line 요약>  (없으면 "체크리스트 없음")

**미검증**
- <조건> — <이유>
```

Do not add sections. Then, when anything failed, ask once: "실패한 항목을 고칠까요?" Fixing is a new task, outside this skill.
