---
name: create-verify
description: >
  Writes a repo's own verify skill at .claude/skills/verify/ — how to launch the app, check
  it is ready, drive it the way a user does, what counts as evidence, and how to clean up —
  plus a checklists/ folder for repo rules. Proves the result end to end once before handing
  it over. The plugin's verify skill reads it. Use on "검증 스킬 만들어줘", "이 저장소 verify
  만들어줘", "create-verify", or when verify reports that the repo has no verify skill and the
  user wants one. Not for running a verification (verify).
---

# Create Verify

Write `.claude/skills/verify/` for the current repo so any session can launch and check the real app the same way. The repo owns the result: it holds repo-specific commands and rules, never secrets.

## Rules

- Write only under `.claude/skills/verify/`. Never change application code or config.
- Never write secrets, tokens, passwords, or personal data. Point to where they come from (an env var name, a vault path) instead.
- Never weaken a check to make it pass. A step that cannot pass yet is written as is and reported.
- Show the draft and get approval before writing files.

## 1. Interview the repo

Read before asking. Find, in this order: `README`, `CLAUDE.md` / `AGENTS.md`, build files, `docker-compose*`, run configs, existing scripts, CI config. Fill these five; ask the user only for what the files do not say.

| Item | Question it answers |
|---|---|
| Surface | What a user touches: HTTP API, web page, CLI, batch job, queue consumer |
| Run | The command that starts it locally, its port, and what it needs (DB, env vars, other services) |
| Ready | How to tell it is up: health endpoint, log line, exit code |
| Drive | How to exercise one real user path: a `curl` with a real body, a browser path, a CLI call |
| Observe | Where the effect shows: response body, DB row, log line, file, message |

Ask at most three questions in one message, each with the guess the files suggest.

## 2. Draft

Use this template. Every section is required; write `없음` with a reason where it truly does not apply.

```markdown
---
name: verify
description: How to launch and check <repo> for verification. Read by devlife:verify.
---

# Verify <repo>

## Gate
- build: `<command>`
- test: `<command>`
- lint: `<command or 없음>`

## Launch
<commands to start what is needed, in order, with the port>

## Ready
<the check that proves it is up, and how long to wait>

## Drive
<one block per user path: the request or action, with a real example input>

## Evidence
<what to record for each path: response, DB query, log line. Name the side effect to check, not only the status code>

## Cleanup
<stop only what Launch started; keep logs and evidence files>

## Gotchas
<what fails silently or differs from a first guess; empty at first is fine>
```

Also create `.claude/skills/verify/checklists/` with one file `repo.md` when the repo has rules worth checking in every diff (naming, required docs, forbidden patterns). One item per line, with an ID: `- R1 <rule>`. Skip the folder when there are none.

Show the draft and ask: "이대로 `.claude/skills/verify/`에 쓸까요?"

## 3. Prove it once

After writing, run the file the way verify will: Gate, Launch, Ready, one Drive path, Evidence, Cleanup. Record each command's result.

- A step that fails: fix the skill file when the instruction was wrong; leave it and report when the app itself fails.
- List every manual step you did that the file does not say (an env var you exported, a container you started). Add it to the file or report it.

## 4. Report

```
**만든 파일**
- .claude/skills/verify/SKILL.md
- .claude/skills/verify/checklists/repo.md (있으면)

**한 번 돌려 본 결과**
| 단계 | 명령 | 결과 |
|---|---|---|

**파일에 없는 수동 단계**
- <step> (없으면 "없음")
```

The files are new and uncommitted. Committing them is the user's call.
