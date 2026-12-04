---
name: writing-check
description: >
  Checks writing that other people will read — documents, Slack messages, emails, PR
  descriptions, Jira tickets, review comments, runbooks, incident reports, error messages,
  release notes, prompts — at the document level and the sentence level before it is sent
  or published, unifies its wording with korean-ste, and fixes what it finds right away.
  Use on "글 점검해줘", "검수해줘", "슬랙 메시지 써줘", "메일 써줘", "발행 전에 봐줘".
  Other skills also call it in their draft-review step. Not for only polishing the style
  of text the user gave, or fitting it to a length.
---

# Writing Check

Check writing that other people will read and fix what fails right away. Show only the final text.

## Rules

- Never change facts, numbers, proper nouns, or quotations.
- Never invent a fact or a source you cannot fix without one. Mark it `[확인 필요]`.
- Keep real guesses as guesses. Never rewrite them as certain statements.
- Never change the check criteria without the user's approval.
- Check only text written or appended in this request.
- When appending to an existing document, check and fix only the appended part.
- Never change content that is already in the file.

## Flow

1. Write the draft.
2. Read `references/cases.md`.
3. Run the document-level check.
4. Run the sentence-level check.
5. Fix what failed right away.
6. Run the wording check.
7. Show the final text only. Do not append a change list.
8. For text published outside, get approval in the calling skill's review step. If no skill called this one (Slack, email), show the final text and send it only after the user approves.
9. When the user reverts a fix or points out a mistake, record it as a case.

## Document-level check

| Item | What to check |
|------|---------------|
| Reader and purpose | A reader with no background can follow it. It is clear what the reader must do. |
| Point and brevity | The point (conclusion or request) comes first. No long sentence lacks a point. Judge background by whether this reader needs it to understand the point. Delete background unrelated to the point and background the reader already knows. Keep needed background and place it after the point. Delete repetition and a re-summary after the conclusion. Never delete facts or evidence. |
| Evidence | Every claim has evidence. If not, mark it `[확인 필요]`. |
| Title and body | The title matches the body. The title alone tells what the text is about. |
| Fact check | Numbers, dates, names, and code identifiers match the source material. Without material, mark them `[확인 필요]`. |
| Term consistency | The same thing has the same word throughout. |
| Sentence headings | A heading that is a sentence carrying the content. Change it to a noun phrase. |
| Frequent headings | A heading every one or two paragraphs. Merge or delete them. |
| Plausible empty phrases | Sounds plausible but has no concrete fact. Replace it with a fact or delete it. |
| Grand endings | Ends by inflating significance or with a forecast. End on the last fact or the next step. |

## Sentence-level check

Go through patterns A–J in `references/sentence-patterns.md`, starting from S1.

- Fix S1 on a single occurrence. Fix S2 at three or more occurrences. Fix S3 only when it overlaps another pattern.
- If the sentence-level change rate passes 30%, warn. If it passes 50%, revert the sentence-level fixes.
- Change G patterns (hedges) to certain statements only when the evidence is in the text.
- For `strict` text (wording-check table below), skip E-1 and E-2 (uniform sentence length, repeated endings). Short, even sentences are the intended form there.

## Wording check

Invoke `korean-ste` with the Skill tool and follow its procedure. Use its Sending mode and pass the level chosen by text type. When appending to an existing document, pass only the appended part.

| Text type | Level |
|------|------|
| Runbook, incident report, error message, release note, prompt or skill instructions | `strict` |
| Slack, documents (Confluence, PR description, Jira) | `standard` |
| Email, review comment | `consistency` |

- Use the fixed text korean-ste returns as is.

## Channel rules

| Channel | Rule |
|------|------|
| Slack | No title. The first line is the conclusion or the request. |
| Email | The subject line alone tells the purpose. The first paragraph holds the request. |
| Documents (Confluence, PR description, Jira) | Apply every document-level check. Follow the calling skill's template for format. |
| Review comment | One point per comment, as short as the point allows. Mark guesses as guesses ("~로 보입니다", "~인지 확인 부탁드립니다"). If a review skill is installed and called this one, follow its tone and length rules instead. |

## Conflict priority

1. Keep facts.
2. Keep real guesses as guesses. Review comments follow the review tone above.
3. The calling skill's format rules (PR template, Confluence format, review comment length).
4. Document-level check.
5. Sentence-level check.
6. Wording check.

## Recording cases

When the user reverts a fix or points one out, record it in `references/cases.md` in its format right away. This file ships in a public plugin: replace company, repository, ticket, and people names with placeholders such as `PROJ-123` and `example-repo`.
When cases pile up for the same item, propose a criteria change to the user. Change this file and `sentence-patterns.md` only after approval.
