# Briefing templates

Headings stay as written. Text under each heading is a guide; replace it.

## Before (no plan document)

```markdown
**할 일** 무엇을, 왜, 위험 — 세 줄 이내
**바꿀 곳** 파일·모듈마다 한 줄: 무엇을 어떻게
**끝의 기준** 끝났다고 판단할 조건과 확인 방법. 확인하지 못한 전제는 `미확인`
**결정할 것** 진행 전에 사용자가 정할 것마다 선택지와 추천. 없으면 이 칸을 뺌
```

## After

```markdown
## 요약
세 줄: 무엇을 바꿨고, 왜, 남은 위험. 다른 사람에게 그대로 말할 수 있는 문장.

## 바꾼 것
클래스가 생기거나 나뉘거나 합쳐졌으면 `코드 모양`부터: 클래스마다 한 줄(`클래스` — 책임, 무엇이 바뀌었나), 최대 5개. 이어서 `새 {X}가 생기면 → {고칠 곳}` 한 줄.
나머지는 파일·모듈마다 한 줄: 무엇을 어떻게. 많으면 `그 밖에 N개 파일: 무엇`. 핵심 변경만 코드 몇 줄. 커밋 해시.

## 계획과 다른 것
에이전트가 혼자 정한 것, 못 끝낸 것. 항목마다 이유와, `decisions.md`에 있으면 `Dec-N: 한 줄 내용`.
없으면 `계획대로`.

## 확인
- 한 것: 조건별 통과·실패·미검증, 실행한 명령
- 남은 것: 배포 뒤 사람이 볼 기능, 남은 위험

## 결정
사용자가 정할 것 전부. 항목마다 선택지와 추천.
- 낼 것·고칠 것·접을 것
- 에이전트가 혼자 정해 승인이 필요한 것
- 남은 질문

고른 것이 머지·배포·문서 반영 승인이 된다.

## 다음을 위해
없는 검사, 가정이었던 제약, 개입 N회.
```

## PR

The After template's first four sections: 요약, 바꾼 것, 계획과 다른 것, 확인. When the repo has a PR template, put each section's content under the template heading that fits it.
