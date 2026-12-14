---
name: pr
description: >
  Opens a pull request for the current branch on whatever host the repo uses. Reads
  `git remote` to pick the tool (GitHub → gh, Bitbucket → bitbucket-pr-creator when it is
  installed), fills the repo's own PR template from the commits and the plan folder, runs
  writing-check on the body, and creates the PR only after the user approves the exact
  title, body, and push. Use on "PR 올려줘", "PR 만들어줘", "풀리퀘 생성해줘", "pr". Not for
  reviewing a PR or answering review comments.
---

# PR

Open one pull request for the current branch. Never push or create anything before the user approves the exact title, body, target branch, and push.

## 1. Read the repo

1. **Branch.** `git branch --show-current`. If it is `main`, `master`, or `develop`, stop: "기본 브랜치에서는 PR을 만들 수 없습니다. 작업 브랜치를 알려 주세요."
2. **Host.** `git remote get-url origin`:
   - `github.com` → GitHub
   - `bitbucket.org` → Bitbucket
   - anything else → say the host and stop.
3. **Target branch.** The user's choice if given; otherwise the remote default (`git symbolic-ref refs/remotes/origin/HEAD`); otherwise ask.
4. **Template**, first match: `.github/pull_request_template.md`, `.github/PULL_REQUEST_TEMPLATE/*.md` (ask which when several), `docs/pull_request_template.md`, `PULL_REQUEST_TEMPLATE.md`, `.bitbucket/` templates. None → the four sections of the briefing PR mode.
5. **Material.** `git log <target>..HEAD`, `git diff --stat <target>..HEAD`, and when it exists the plan folder `docs/spec/{ticket}-{slug}/plan.md` (intent, deploy tasks, manual checks). A verify report from this session counts as 확인 방법 evidence.
6. **Ticket key.** From the branch name or commits, pattern `[A-Z]+-\d+`. Use it in the title when the repo's recent PR titles do.

## 2. Draft

- Title: match the style of the repo's recent PR titles or commits.
- Body: read `briefing`'s `SKILL.md` and follow it in PR mode, giving it the target branch. With a template, put each of its sections under the template heading that fits. Leave out `docs/spec/**` from file lists and summaries. Small change, small body. Do not restate identifiers the diff already shows.
- Read `writing-check`'s `SKILL.md` and follow it on the body; use the final text it produces.

## 3. Confirm

Show, then ask once:

```
**대상** <branch> → <target> (<host>)
**push** 필요함 / 필요 없음 (원격보다 N 커밋 앞섬)
**제목** <title>
**본문**
<body>
```

"이대로 push하고 PR을 만들까요?" Change only what the user points out and show it again.

## 4. Create

After approval only:

1. Push when needed: `git push -u origin <branch>`.
2. Create:
   - GitHub: `gh pr create --base <target> --head <branch> --title <title> --body-file <file>`.
   - Bitbucket: when `bitbucket-pr-creator` is in the available skill list, read its `SKILL.md` and follow it, passing the target branch, the approved title, and the approved body; it adds default reviewers and asks its own final confirmation. Otherwise give the user the compare URL `https://bitbucket.org/<workspace>/<repo>/pull-requests/new?source=<branch>&dest=<target>` with the approved title and body to paste.
3. Report the PR URL. If creation failed, report the error output; never retry with a changed title or body without asking.
4. When the PR is the last step the user asked for, read `briefing`'s `SKILL.md` and follow it in After mode.
