# pr

현재 브랜치의 PR을 저장소가 쓰는 곳에 올립니다. `git remote`로 GitHub(`gh`)인지 Bitbucket(`bitbucket-pr-creator`, 설치돼 있으면)인지 고르고, 본문은 `briefing` PR 모드(요약, 바꾼 것, 계획과 다른 것, 확인)로 만들고, 저장소 PR 템플릿이 있으면 그 칸에 나눠 넣습니다. 본문은 `writing-check`로 점검하고, 제목·본문·push를 확인받은 뒤에만 만듭니다.

## 언제 사용하나요?

- 작업 브랜치를 PR로 올릴 때
- `verify` 다음 단계로

> PR 리뷰나 리뷰 댓글 답변에는 쓰지 않습니다.

## 트리거 문구

```
"PR 올려줘"
"PR 만들어줘"
"풀리퀘 생성해줘"
"pr"
```

## 지키는 규칙

- 제목·본문·대상 브랜치·push를 확인받기 전에는 push도 생성도 하지 않는다
- 기본 브랜치(main, master, develop)에서는 만들지 않는다
- 실패하면 제목·본문을 바꿔 다시 시도하지 않고 오류를 보고한다

## 실행 흐름

1. **저장소 읽기** — 브랜치, 호스트(`git remote`), 대상 브랜치, PR 템플릿, 커밋·diff·계획 폴더, 티켓 키를 확인합니다.
2. **초안** — 최근 PR 제목 형식을 따릅니다. 본문은 `briefing` PR 모드로 만들고, 템플릿이 있으면 맞는 칸에 넣습니다. `docs/spec/**`는 빼고, 작은 변경은 본문도 짧게 씁니다. `writing-check`로 점검합니다.
3. **확인** — 대상, push 필요 여부, 제목, 본문을 보여 주고 한 번 묻습니다.
4. **생성** — push 후 GitHub는 `gh pr create`, Bitbucket은 `bitbucket-pr-creator`(없으면 PR 생성 URL과 제목·본문)를 씁니다. PR URL을 알려 줍니다.
5. **브리핑** — PR이 사용자가 요청한 마지막 단계면 `briefing`으로 작업 후 브리핑을 합니다.

## 관련 스킬

- [verify](./verify.md) — PR 전에 검증
- [briefing](./briefing.md) — 본문과 작업 후 브리핑
- [writing-check](./writing-check.md) — 본문 점검
