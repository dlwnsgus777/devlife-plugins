# Changelog

## [Unreleased]

---

## 2026-12-18

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-subagent` | `3.5.0` | 실행 방식과 무관한 규칙을 `tdd-agent-team`과 맞춤: RED는 `test-writing`을 따르고 프로덕션 코드를 열지 않음(스텁은 오케스트레이터가 작성, 구현 범위는 RED가 읽지 않는 `scope.md`로 분리). GREEN·REFACTOR는 팀과 같은 구현·리팩터링 가이드를 읽음. 프로젝트 테스트 관례가 이름 규칙보다 우선. 태스크마다 커밋할지 묻고, 최종 리뷰 반영 범위는 사용자가 고름. 요구사항에 없는 동작을 더하는 지적은 `[new behavior]`로 따로 보여 주고 추천하지 않음. 최종 리뷰를 관점별 리뷰어 3명(도메인 · 테스트 · 설계)이 병렬로 함 |
| `tdd-agent-team` | `2.9.0` | `review-design`이 의존성 방향(도메인은 인프라를 모름)과 레이어 안티패턴을 확인 |

---

## 2026-12-16

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `2.3.0` | 목표 구조 선택지마다 `새 {X}가 생기면 → {고칠 곳}`을 보여 주고, 고른 줄을 `Dec-N`에 남김 |

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `briefing` | `1.2.0` | 클래스 모양이 바뀌면 바꾼 것 칸에 코드 모양(최대 5개)을 표시. 계획 때 고른 구조 문장이 실제 코드와 맞는지 확인 |

---

## 2026-12-15

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `2.8.0` | owner 변경 알림을 넘김으로 인정해 리드 재전송 중복 제거. GREEN·REFACTOR가 테스트 없는 계획 동작을 `gap`으로 보내면 리드가 바로 태스크 추가. 앞 태스크 변경으로 통과하는 태스크는 확정 전에 합침 |
| `tdd-agent-team` | `2.7.0` | RED가 실패 실행 결과를 `red-check.log`에 남기고, GREEN은 구현 전에 테스트를 다시 돌리지 않고 그 기록으로 실패를 확인 — 태스크마다 테스트 실행 1회(컴파일 포함 2회) 감소 |
| `briefing` | `1.1.0` | 작업 전 브리핑에 결정할 것 칸 추가. 작업 후 결정 칸에 혼자 정해 승인이 필요한 것과 남은 질문 추가. 문서 번호는 `Dec-8: 내용`처럼 내용과 함께 씀 |

---

## 2026-12-14

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `briefing` | `1.0.0` | 신규 — 맡긴 작업 브리핑. 계획 문서 없이 코드를 고치기 전 작업 전 브리핑(할 일, 바꿀 곳, 끝의 기준), 요청한 마지막 단계 뒤 작업 후 브리핑(요약, 바꾼 것, 계획과 다른 것, 확인, 결정, 다음을 위해), PR 본문용 4칸. 못 끝낸 일은 `IMPOSSIBLE.md`, 측정값은 `runs.md`에 덧붙임. `briefing.local.md`로 칸 추가 |
| `devlife-mode` | `1.3.0` | 기본 playbook 3개(`dev-work`, `bug-fix`, `investigation`) 추가, 개인 playbook이 같은 이름이면 대신하고 `extends:`면 덧붙임. 기본 principle에 작업 전·후 브리핑 추가. 규칙표에 playbook 3줄과 `briefing` 줄 |
| `pr` | `1.1.0` | 본문을 `briefing` PR 모드로 만들고 템플릿이 있으면 그 칸에 넣음. PR이 요청의 끝이면 작업 후 브리핑 |

---

## 2026-12-11

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `rework` | `1.0.0` | 신규 — 모든 세션에서 사용자가 AI 결과를 고친 순간을 `scripts/rework.py`로 모아 `claude -p`로 분류(`rework.md`, 날짜별 비율 `daily.md`). 2번 넘게 반복된 묶음을 검사 → principle → 체크리스트 → routing → 스킬 수정 순으로 가장 강한 자리에 제안하고 승인한 것만 씀. 부를 때만 실행 |
| `devlife-mode` | `1.2.0` | 기본 principle "끝났다고 말하기 전에 확인"(실제 결과를 보고 근거를 적음) 추가. 여러 단계 작업 시작 때 `~/.claude/devlife/principles.local.md`를 읽고 해당 principle 파일을 읽어 적용, 답에 바꾼 결정을 적음. 규칙표에 `rework` 줄, `create-verify` 줄 삭제 |
| `create-verify` | 삭제 | 스킬 삭제. `verify`는 저장소에 `.claude/skills/verify/`가 있으면 계속 읽음 |

## 2026-12-09

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-mode` | `1.1.0` | 승인된 계획을 TDD로 넘길 때 방식을 말하지 않았으면 `tdd-subagent`·`tdd-agent-team` 중 고르게 묻고 하나를 추천(순서가 묶인 태스크 → subagent, 독립 태스크 여러 개 → team). PR까지 가는 경로의 fallback도 같음 |

## 2026-12-04

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-mode` | `1.0.0` | 신규 — 진입 스킬. 규칙표로 개발 요청을 스킬에 보냄(내 규칙표 우선, develop-flow는 설치 시에만), `signals.md` 신호 기록과 문턱 넘을 때 playbook·규칙표 줄 제안, "devlife 회고". 규칙표에 verify·create-verify·pr 줄. SessionStart 훅 `session-start` 추가, Codex는 AGENTS.md에 안내 |
| `verify` | `1.0.0` | 신규 — GATE, 독립 검증 서브에이전트, 체크리스트 리뷰(`~/.claude/devlife/checklists/`, 저장소 `.claude/skills/verify/checklists/`), 조건별 통과·실패·미검증 보고. 에이전트 `checklist-reviewer` 추가 |
| `create-verify` | `1.0.0` | 신규 — 저장소 `.claude/skills/verify/` 작성(Gate·Launch·Ready·Drive·Evidence·Cleanup·Gotchas, `checklists/repo.md`), 한 번 돌려 보고 넘김 |
| `pr` | `1.0.0` | 신규 — `git remote`로 PR 도구 선택, 저장소 템플릿 채우기, writing-check 점검, 확인 후 push·생성 |
| `korean-ste` | `2.0.0` | 읽기 방식·보낼 글 방식으로 나눔. 직접 부르면 글을 포맷(설명·작업 제안·조사 결과)에 다시 담고 `scripts/check.py`로 검사(글로벌 `ste-rewrite`를 옮김, 조사 결과 포맷 추가). 결과는 고친 글만 보여 주고, 용어 지도는 묻지 않고 적용, 용어집 제안과 `korean-humanizer` 언급 제거. 읽기 방식 출력의 칸 제목은 굵은 글씨로. 린터가 "~해 주세요"·"~하세요"를 해요체로 세지 않음 |
| `writing-check` | `1.0.0` | 신규 — 글로벌 스킬을 플러그인으로 옮김. 본문 영어화, 사례의 회사 정보를 가짜 값으로 교체, 리뷰 댓글 말투를 본문에 직접 적음. korean-ste를 보낼 글 방식으로 부르고 최종본만 보여 줌 |

---

## 2026-11-23

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-write` | `1.4.0` | 4. Verification 테스트를 Phase 안에서 기능별로 묶음(`#### 기능 이름`), 경계 값은 테스트 항목 아래 하위 불릿으로 적음 |
| `plan-creator` | `2.2.0` | plan-write에 Phase별 테스트를 기능별로 묶어 넘김 |
| `plan-write` | `1.5.0` | 배포 전 작업과 Backlog 항목을 체크리스트 대신 불릿으로 적음 |

---

## 2026-11-19

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `korean-ste` | `1.0.0` | 신규 — 문서 안의 용어·말투·단위·코드 표기 통일(`TERM`·`STYLE`·`UNIT`·`CODE`), `strict` 수준에서 문장 길이·한 문장 한 지시·조건 먼저·모호한 표현 검사(`LEN`·`MULTI`·`COND`·`VAGUE`). 정규식 린터 `scripts/lint.py` 포함 |
| `korean-ste` | `1.1.0` | 점검 범위 규칙 추가 — 이번에 새로 쓰거나 덧붙이는 글만 점검, 파일에 이미 있는 내용은 고치지 않음. 용어 지도는 기존 문서 기준으로 만들어 새 부분에만 적용, 린터는 덧붙이는 부분만 대상 |

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-write` | `1.2.0` | 수동 확인을 기능별 체크리스트로 바꿈 — 항목마다 행동 → 보이는 결과, 이번 변경으로 달라지는 동작만, 확인 시점·환경은 맨 위 한 줄, 날짜를 정한 DB 확인은 따로 묶음 |
| `plan-creator` | `2.1.0` | plan-write에 기능별 수동 확인 시나리오와 확인 시점을 넘김. 자체 검증 10번 추가 — 바뀌는 진입점마다 수동 확인 묶음이 있는지 확인 |
| `plan-write` | `1.3.0` | 헤더의 `base:` 줄 제거 |
| `decision-write` | `1.1.1` | 파일에 붙인 순간부터 기존 항목으로 명시 — 같은 세션·승인 전 항목도 수정 금지, 결정이 바뀌면 새 Dec 추가 + 기존 항목에 `[SUPERSEDED by Dec-N]` |

---

## 2026-11-18

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `decision-write` | `1.1.0` | 결정 항목을 불릿 형식으로 바꿈 — 칸마다 불릿 하나, 옵션은 하위 불릿, 불릿 사이 빈 줄 없음 |
| `plan-write` | `1.1.0` | `1. Context > 배경`을 줄글 대신 불릿으로 씀 — 불릿 하나에 사실 하나 |
| `plan-creator` | `2.0.2` | 질문의 옵션 대신 사용자가 직접 낸 안(예: "A, B 말고 C로 하자")을 `user-suggested`로 기록 |
| `plan-creator` | `2.0.1` | 작업 폴더 이름에서 날짜를 뺌 — `docs/spec/{티켓}-{slug}/`, 티켓이 없을 때만 `docs/spec/{날짜}-{slug}/` |
| `plan-write` | `1.0.1` | 설명의 작업 폴더 경로를 새 이름 규칙에 맞춤 |
| `decision-write` | `1.0.1` | 작업 폴더 경로를 새 이름 규칙에 맞춤 |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-subagent` | `3.4.0` | RED·GREEN 결과에 `decisions:` 줄 추가. 사이클 리뷰 통과 후 계획이 정하지 않은 선택을 `decision-write`로 `ai-selected` 기록, 계획·유효한 Dec와 어긋나면 결정 충돌로 처리 |
| `tdd-agent-team` | `2.6.0` | `tdd-red`·`tdd-green` 결과에 `decisions:` 줄 추가. 최종 검수 통과 후 리드가 모아 `decision-write`로 한 번에 기록 |

---

## 2026-11-17

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `2.0.0` | 계획을 파일 1개에서 작업 폴더 `docs/spec/{날짜}-{티켓}-{slug}/`로 변경 — `plan.md`는 `plan-write`, `decisions.md`는 `decision-write`로 씀. 함정·정비·API·비즈니스 로직·구현 대상 파일·코드 스니핏은 `plan.md` 안(Context와 Phase별 상세)으로 옮김. 묻지 않고 정한 결정도 `ai-selected`로 기록, 기존 폴더의 유효한 결정은 다시 묻지 않음. 자체 검증 9항목 |
| `plan-write` | `1.0.0` | 신규 — `plan.md` 7개 섹션 작성(코드 작업이면 Phase마다 구현 대상 파일·API·비즈니스 로직·코드 스니핏), 경계가 있는 규칙은 경계 값과 바로 앞 값을 테스트에 명시. 갱신 모드는 Phase 상태·Verification 체크·Backlog 추가·대체된 결정 반영만 |
| `decision-write` | `1.0.0` | 신규 — `decisions.md`에 Dec를 덧붙이기만 함(형식은 `assets/decision-template.md`, 템플릿 밖 칸 금지). 기존 결정을 뒤집을 땐 멈추고 승인 후 새 Dec + `[SUPERSEDED by Dec-N]` |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-subagent` | `3.3.0` | 계획에 Phase 표가 있으면 Phase가 끝날 때 `plan-write`로 상태 갱신. 유효한 결정을 `context.md`로 전달하고, 결정과 부딪히면 멈춰 사용자 승인 후 `decision-write`로 기록. 범위·함정은 계획 문서의 섹션 이름이 아닌 내용으로 찾음 |
| `tdd-agent-team` | `2.5.0` | 최종 검수 통과 후 `plan-write`로 Phase 상태 갱신. 결정과 부딪힌 `blocked`는 리드가 사용자 승인 후 `decision-write`로 기록 |

---

## 2026-11-12

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.14.1` | Explore 서브에이전트는 Glob·Grep·Read 도구만 쓰고 Bash는 쓰지 않음. Explore가 없을 때 직접 탐색도 같은 도구로 |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `2.4.0` | `tdd-refactor` 리팩터 안전망을 리팩터 후 한 번만 실행하고, 범위를 그 태스크의 `test_methods` + `task.md`의 `regression:` 줄로 축소. 실패 시 전부 되돌려 재실행하고, 되돌려도 실패하면 `blocked.md`로 리드에게 보고. Fixes 실행도 수정한 태스크 범위로 축소. 회귀 세트는 정비 안전망과 최종 검수 전용 |

---

## 2026-11-05

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.14.0` | 단계·스캔마다 목적 명시, 장황·모호한 표현 정리(요구사항 문서 용어 통일, 작성 스타일에 모호한 말·군더더기 금지). `[사용자확인]`은 실제 답이 있을 때만 붙이고 자체 검증에서 확인. 격리 불변성은 문서나 답이 분리를 정했을 때만 쓰고 Step 2에서 질문. 탐색 카테고리 1을 모든 진입점으로 확장, 목표 구조 후보 수 상한 제거, 테스트 없는 정비 대상은 필요한 특성화 테스트를 후보에 표시. 질문은 핵심과 이유만. 문장 확인은 패턴 검색 한 번 + 섹션별 일괄 수정. 섹션 7은 계획을 바꾸는 질문만 남기고 기존 동작을 따른 선택은 따로 적음. 섹션 0·6·8 규칙은 템플릿으로 이동. Step 5는 `AskUserQuestion`·Skill 도구로 인계. `SKILL.md`·템플릿(skills/codex)·docs·README 동기화 |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `2.3.0` | 테스트 컨벤션은 프로젝트 지침에 있거나 기존 테스트 3개 이상이 공유할 때만 기록. RED는 `task.md`의 입력에도 "구현을 구분하는 입력" 규칙을 적용하고, `review-test`는 그럴듯한 잘못된 구현이 통과하는 테스트를 Important로 지적. 최종 검수·리뷰·요약을 `references/final-stages.md`로 옮겨 마지막 Refactor 뒤에 읽음. 운영 코드가 바뀌지 않은 리뷰 수정은 `test:`로 커밋 |
| `test-writing` | `1.1.0` | "구현을 구분하는 입력" 규칙 추가 — 테스트마다 가장 그럴듯한 잘못된 구현을 떠올려, 그것도 통과하면 실패할 때까지 입력을 바꾸거나 추가 |

---

## 2026-11-04

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `2.2.0` | 팀원·리뷰어 정의와 참조 가이드 정리(목적 명시, 다른 에이전트 동작 서술 제거, 메시지는 `SendMessage`). 태스크별 커밋 옵션(Setup 5에서 선택, `tdd-refactor`가 사이클마다 `feat:` 커밋, 수정은 `fix:`·`refactor:`로 분리). GREEN↔RED `compile-error` 메시지 추가. 계층·안티패턴·재사용 규칙을 리팩터링 가이드로 옮기고 Refactor에서 새 클래스 생성 허용. 세션 파일 4개(`tidy-finished`·`cycle-finished`·`deferred`·`final-review`) 제거. `fixes.md` 결과 섹션은 `## *-result`, 반박 파일은 관점 이름. 코드에 세션용 표기 금지. 리뷰어 미보고 시 리드 재전송 절차 |

---

## 2026-11-03

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `2.1.0` | 스킬 md 내용 다듬기. 태스크 결과를 `task.md` 섹션으로 모으고 메시지는 `READ <path>#<section>`으로 가리킴. 정비 안전망은 Setup 4에서 고르고 빈 안전망은 Setup 5에서 질문, 실행은 `tdd-refactor`가 맡음. Tidy First는 항상 커밋(누가 할지만 질문). 빠진 넘겨주기는 리드가 직접 재전송. 최종 리뷰 diff는 세션 시작 커밋 기준(git이 아니면 바뀐 파일 목록). worktree에서도 `info/exclude`가 적용되도록 `--git-common-dir` 사용 |

---

## 2026-10-27

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.13.0` | 불변성 ID(`INV-xxx`) 제거 — 섹션 2 표의 ID 열, 섹션 6 가드 절 ID 주석, 섹션 8 ID 참조 삭제. 자체 검증 6번은 불변성 문장으로 대조. 사람이 ID로 문서를 읽지 않고 TDD 스킬이 직접 번호를 매기므로 계획 문서에서는 쓸모가 없었음. `SKILL.md`·템플릿(skills/codex)·docs·README 동기화 |

---

## 2026-10-26

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-subagent` | `3.2.1` | 정비 항목 스캔 조건을 "문서에 항목 없음" → "문서가 정비 여부를 다루지 않음"으로 변경 — plan-creator 섹션 0의 `해당 없음 — 이유`를 결정으로 보고 다시 스캔하지 않음 |
| `tdd-agent-team` | `2.0.2` | 위와 같은 스캔 조건 변경 |
| `tdd-subagent` | `3.2.0` | Tidy First 단계 추가 — 문서의 정비 항목을 위치가 아닌 내용으로 인식하고, 없으면 `tidy-first-scan.md`로 후보를 찾아 승인분만 정비. 첫 사이클 전에 기준선 실행 → REFACTOR 에이전트 Tidy First 모드 → 범위·테스트 변경 검수 → `refactor` 커밋 여부 확인. 정비 항목이 태그 없는 태스크로 남아 건너뛰어지던 문제. 안전망 테스트가 없으면 정비 전에 사용자에게 확인 |
| `tdd-agent-team` | `2.0.1` | 정비 항목의 안전망 테스트가 없으면 `tidy.md`를 쓰기 전에 사용자에게 확인 — 빈 기준선이 통과로 처리되던 문제 |

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.12.0` | Landing spot scan·Variation point scan·Two-case rule을 Target structure scan으로 교체 — 요구사항이 무리 없이 들어갈 목표 구조를 먼저 그리고, 기존 코드를 그 구조로 옮기는 정비를 Tidy First로 끌어냄. 기존 틀·설계 유지, 쉬운 반영과 복잡도·위험을 함께 비교, 후보 2~3개를 Step 2에서 사용자가 고름. 섹션 0-1·0-2를 한 표(목표 구조·정비·영향 범위·본 작업에서 추가할 것 + 결정 근거)로 합치고, 기존 코드 수정 시 섹션 0은 `해당 없음 — 이유`로라도 항상 둠. Step 4의 0-2 승인 질문 제거. 막는 지점이 없으면 정비하지 않아 요구사항이 기존 구조에 분기로 덧붙던 문제. `SKILL.md`·템플릿(skills/codex)·docs·README 동기화 |
| `plan-creator` | `1.11.1` | Writing Style 추가 — 한 문장에 사실 하나, 괄호 보충 금지, 표 셀은 결정 + 이유 한 문장, 불변성은 규칙 문장 2개까지, 중복 아닌 사실은 지우지 않음. 섹션 3 항목 형식 변경 — 현재 코드는 위치마다 한 줄, `→ 신규는`은 지시가 여러 개면 번호 목록, `기존 코드 수정 여부` → `기존 코드`(이유 한 문장). 자체 검증에 7번 문장 점검 추가. 문장이 사실 여러 개를 이어 붙여 계획 문서가 장황하던 문제. `SKILL.md`·템플릿(skills/codex)·docs·README 동기화 |

---

## 2026-10-21

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.11.0` | Step 1에 Placement scan 추가 — 새 클래스마다 같은 기능·같은 역할의 기존 클래스 위치를 기본값으로 삼고, 벗어나거나 기능이 여러 위치에 흩어져 있으면 Step 2로 넘김. Step 2 질문 대상에 코드·프로젝트 규칙으로 정해지지 않는 배치 추가, Explore 카테고리 1에 패키지 경로 추가. 새 파일 위치를 점검하는 단계가 없어(Landing spot scan은 기존 코드 수정 시에만) 배치가 코드 추론으로 조용히 확정되던 문제. 패키지 구조는 가정하지 않고 탐색 결과에서 읽음. `SKILL.md`(skills/codex)·docs·README 동기화 |

---

## 2026-10-20

### devlife-review

| Skill | Version | Change |
|-------|---------|--------|
| `grill-me` | 삭제 | 사용하지 않아 제거 (`devlife-review` 그룹도 함께 제거) |

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `project-history` | 삭제 | 사용하지 않아 제거 |

### Agents

| Agent | Change |
|-------|--------|
| `code-analyzer` | 삭제 — 참조하는 스킬 없음 |
| `spring-backend-developer` | 삭제 — 참조하는 스킬 없음 |

---

## 2026-10-08

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `2.0.0` | 팀원 자율 기동으로 재설계. 팀원은 `READY` 후 공유 작업 목록에서 자기 Task를 가져가고 RED → GREEN → `tdd-refactor` → 다음 태스크로 직접 넘김(리드는 첫 작업을 보내지 않음). Task 도구 필수·messages 모드 삭제. 태스크별 영향 범위로 순서 결정(겹치면 앞 태스크 리팩터링 후, 아니면 병렬). 스폰 프롬프트 대신 `context.md` + 역할별 `roles/{이름}.md`. 리팩터링을 사이클 끝으로 옮겨 `tdd-refactor`가 태스크 범위 안의 프로덕션·테스트를 정리(테스트는 단언·수 불변, 범위 밖은 `deferred` → `review-design`), 마무리의 일괄 리팩터링·테스트 정리 단계 삭제. 리드 태스크별 검수를 모든 리팩터링 후 최종 검수 1회로 통합, 막힌 태스크는 세션을 멈추지 않음. 팀원 정의를 `devlife` 플러그인 에이전트(`devlife:tdd-*`)로 옮기고 `~/.claude/agents/` 설치 단계 삭제. 첫 보고를 도구 목록 대신 `READY` 한 줄로. 테스트 작성 규칙을 `test-writing` 스킬로 분리. 테스트 삭제는 리드 판단(RED는 처음부터 통과한 테스트를 `already_passing`으로 남기고 지목된 것만 삭제), 최종 리뷰의 동작 수정도 RED 실패 테스트부터(`fixes.md` 한 파일), 리뷰 지적 목록은 질문과 같은 메시지에, `deferred`가 없으면 `deferred.md`를 만들지 않음 |
| `test-writing` | `1.0.0` | 신규. `tdd-agent-team`의 테스트 작성 가이드를 독립 스킬로 분리 — "테스트 작성해줘" 등으로 단독 호출, RED·`tdd-refactor`·`review-test`가 같은 파일을 `Read`로 읽음. 이번 세션에 쓴 테스트도 스스로 판단해 합치거나 지우지 않음(작업을 지시한 쪽이 결정) |
| `test-writing` | `1.0.1` | 테스트 우선 과정 안내를 `test-driven-development` 대신 `tdd-agent-team`·`tdd-subagent`로 변경 |
| `test-driven-development` | 삭제 | 사이클은 `tdd-agent-team`·`tdd-subagent`, 테스트 작성 규칙은 `test-writing`과 겹쳐 제거 |

---

## 2026-10-07

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `1.4.0` | 산출물 경로를 `.tdd-agent-team/`에서 `_workspace/tdd-agent-team/`으로 이동(git exclude 항목 포함). 기존 `.tdd-agent-team/` 세션은 새 경로에서 인식되지 않음 |
| `tdd-subagent` | `3.1.0` | 산출물 경로를 `.tdd-subagent/`에서 `_workspace/tdd-subagent/`으로 이동(git exclude 항목 포함). 기존 `.tdd-subagent/` 세션은 재개 대상으로 인식되지 않음 |

---

## 2026-10-06

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-agent-team` | `1.3.0` | 실사용 회고 반영. 태스크가 1~2개면 Setup 5에서 `tdd-subagent` 전환을 제안(병렬 이득보다 팀 비용이 큼, 확정 태스크를 그대로 넘김). 팀원 첫 작업은 `tools-{name}.md` 첫 보고를 받은 뒤에만 전송(막 뜬 팀원의 메시지 유실·재전송에 따른 중복 보고 방지), 재전송 전 Task owner·상태 또는 결과 파일로 착수 여부 확인 |
| `tdd-agent-team` | `1.2.1` | 팀원 정의에 표시 색 추가 — `tdd-red`는 `color: red`, `tdd-green`은 `color: green`(작업 목록·대화 기록 표시). 동작 변경 없음 |
| `tdd-agent-team` | `1.2.0` | 완료된 세션을 다음 실행에서 묻지 않고 보관 — 종료 시 `session.md` 끝에 `session: COMPLETE`를 남기고, Setup 1은 이 표시가 있으면 바로 `archive-{시각}/`으로 옮긴 뒤 한 줄로 알림. 표시가 없는(중단된) 세션만 보관 여부를 물음. 기존에는 정상 종료한 세션도 매번 질문함 |
| `tdd-agent-team` | `1.1.0` | Task 도구(`TaskCreate`·`TaskGet`·`TaskList`·`TaskUpdate`)가 있으면 공유 작업 목록 사용 — 작업 md 하나에 Task 하나, description은 `READ <경로>` 한 줄. 사이클 Task는 RED·GREEN이 owner를 바꿔 가며 공유하고 GREEN이 `completed`, 리드는 사후 검수 후 실패 시 다시 엶. owner 변경은 알림이 아니라 `READ` 메시지는 유지. Task 도구가 없으면 `CLAUDE_CODE_ENABLE_TODO_TOOLS=1` 추가를 제안하고 거절 시 메시지 방식. `session.md`는 유지. 리드는 결과 통합·검수·에러 처리만 맡고 팀원끼리 직접 소통 — 사이클 중 스텁 요청은 RED → GREEN, 테스트 수정 목록은 `tdd-refactor` ↔ RED. 리팩터링에 클래스당 책임 하나 점검 추가(한 문장 서술·필드/의존성 묶음·변경 이유, 둘 이상이면 Extract Class 또는 미룬 이유), 이미 있는 책임 분리는 YAGNI 위반이 아님을 명시, 리드 Refactor Check가 `responsibilities` 기록을 확인 |

---

## 2026-10-01

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-subagent` | `3.0.0` | `tdd-team` → `tdd-subagent`로 이름 변경. 오케스트레이터가 서브에이전트를 순차 호출하는 구조라 Claude Code agent teams가 아님을 이름에 반영. 작업 디렉터리 `.tdd-team/` → `.tdd-subagent/`(기존 세션 재개 불가), 트리거 "TDD 팀 만들어" 제거. 동작 변경 없음 |
| `tdd-agent-team` | `1.0.0` | 신규. agent teams 위에서 `tdd-red`·`tdd-green` 팀원이 병렬로 TDD를 진행(RED-(N+1)과 GREEN-N 동시). 내용은 md 파일·메시지는 `READ <경로>`만, RED → GREEN 직접 전달하고 리드는 관리만. 팀원 역할은 user 범위 에이전트 정의(`tdd-red`·`tdd-green`·`tdd-reviewer`)로 시스템 프롬프트에 주입하고 `tools`로 제한 — 스킬이 Setup에서 `~/.claude/agents/`에 설치. 플러그인 에이전트로 두지 않은 이유: agent teams는 project·user·managed 범위 정의만 팀원에 적용하고 플러그인 정의는 오류 없이 무시함(실제 실행에서 확인). 경로 단위 격리(RED 구현 코드 읽기 금지, GREEN 테스트 수정 금지)와 실패 확인은 hook 없이 지시문 + GREEN의 red check로 운영하고, 리드가 태스크마다 기계적 검수(`red-check.log` 존재·수정 파일 범위·메서드 재실행)로 확인, 최종 테스트와 리뷰어가 사후 확인. 메서드 단위 테스트 실행, 스텁은 리드가 일괄 생성, 최종 리뷰어 3명(Critical/Important 지적이 있을 때만 해당 지적 교차 반박), 사용자 확인 2회, 시작 시 실제 받은 도구 목록 보고, 재개 미지원. 입력 문서에 없는 항목은 리드가 탐색으로 정하고 태스크 확정 때 확인 — In-scope·Out of scope·함정, 회귀 테스트 묶음(수정 파일을 다루는 기존 테스트는 항상 포함), 불변성 ID. GREEN은 테스트를 통과하는 최소 코드만 쓰고, 구조·품질은 `tdd-refactor` 팀원이 맡음 — 사이클 전 Tidy First 정비(문서 양식이 아니라 "동작 유지·구조 선변경"이라는 내용으로 식별, 문서에 없으면 리드가 `references/tidy-first-scan.md`로 후보를 찾아 사용자 승인분만), 사이클 후 세션 구현 코드 일괄 리팩터링(동시 수정 충돌을 피하려 사이클 중에는 정리하지 않음), 테스트가 따라가야 하면 기계적 수정 목록을 RED가 반영, 리드가 안전망 전후 통과로 검수, Tidy First 뒤 `refactor` 커밋 분리 여부 확인. 규칙 문서는 `references/test-writing.md`(RED·`review-test`), `implementation.md`(GREEN), `refactoring.md`(`tdd-refactor`)로 분리, `review-design`은 뒤의 둘을 참조(모두 언어 무관 원칙 + Java 예시, 글로벌 CLAUDE.md 규칙 반영, Java가 아니면 그 언어 표현 사용). 테스트 컨벤션은 기존 테스트·프로젝트 지침에서 확인한 것만 기록(없으면 가이드를 따름). 리드 태스크 검수는 `green-result.md`(메서드 id·`red-check.log` 경로 포함)만 읽음. 최종 리뷰 반영 질문에 Minor도 한 줄 요약으로 함께 보여 주고(Minor뿐이어도 질문), 답을 받을 때까지 팀원 유지. 환경 변수 확인은 `printenv`, git exclude 등록은 `Read`/`Edit`로, 태스크 폴더는 `task.md` 작성 시 생성(권한 프롬프트 감소) |
| `devlife` (hooks) | — | `allow-tdd-artifact`가 `.tdd-subagent/`·`.tdd-agent-team/`를 허용하도록 디렉터리 목록화 |

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.10.0` | Step 5 핸드오프를 `tdd-subagent`(순차) / `tdd-agent-team`(병렬 팀) 선택 질문으로 변경. 템플릿·본문의 `tdd-team` 표기를 "TDD 스킬"로 일반화. Codex 사본은 `tdd-subagent`로만 핸드오프 |
| `spec-creator` | `1.1.1` | 체인 표기 `tdd-team` → `tdd-subagent` |
| `devlife-brainstorming` | `1.10.1` | 체인 표기 `tdd-team` → `tdd-subagent` |

---

## 2026-09-29

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.9.0` | `0-1. Tidy First` 기준을 코드 냄새에서 **이번 요구사항이 한 곳에 들어갈 수 있는가**로 변경. 예시가 Extract Method·Guard Clause뿐이고 후보를 찾는 스캔이 없어 메서드 단위 정비로만 수렴하던 문제. Step 1의 "Existing code modification"을 Landing spot scan으로 교체해 막는 지점을 찾고, 정비 단위는 메서드·클래스 무관. 요구사항이 닿지 않는 냄새는 제외. 템플릿 표에 `요구사항 수용을 막는 지점`·`정비 후 요구사항이 들어갈 자리` 컬럼 추가, 자체 검증 5번을 Section 0 전체로 확장(`0-1` 항목은 섹션 8 연결 필수). `SKILL.md`·템플릿(skills/codex)·docs·README 동기화 |

---

## 2026-09-22

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.8.0` | 깊이 판정(Step 0) 제거. 코드를 한 줄도 보기 전에 Minimal/Standard/Comprehensive를 분류하고 사용자 확인까지 받던 단계였는데, 판정 근거가 없는 데다 실제로 정하던 것들이 서로 다른 질문이었음 — 탐색 반경, 질문 수, 추상화 제안 여부, 리스크 노트. 공통 레이블을 씌운 탓에 각 지점에서 조금씩 틀린 답을 냈고, 특히 탐색 카테고리를 깊이별로 잘라내던 부분은 **요청하지 않은 카테고리는 필요했다는 사실조차 나중에 알 수 없는** 일방향 결정이었음.<br><br>대체 — ⑴ 탐색 반경은 Step 1의 규칙 한 줄로("요청이 지목한 대상을 포함하는 가장 좁은 범위에서 시작하고, 결과가 경계에 닿으면 넓혀 재탐색"), **범위는 잠정·카테고리 목록은 고정**. 8개 카테고리를 항상 전부 요청하고, 생략은 근거 기반 1건만 유지(스펙이 불변성을 확정했으면 6번). ⑵ 질문 수 2~4/5~8/8~12 제거 — 이미 "target, not a cap"이라 구속력이 없었고, 개수는 탐색 결과가 정함. ⑶ 템플릿 섹션 생략 기준을 깊이에서 **Step 1·2가 아무것도 내놓지 못했을 때**로 이동. ⑷ two-case rule에 조건 추가 — **이번 요구사항이 그 축에 케이스를 추가할 때만** 제안. 기존에 "Minimal이면 variation point 스캔 생략"이 대리하던 조건을 직접 기술한 것으로, 버그 수정이 추상화 제안으로 번지는 경로를 정확히 막음. ⑸ brownfield/greenfield 사전 구분 제거 — Step 1이 코드를 보고 내리던 판정과 중복이었음. 262줄 → 228줄. `SKILL.md`(skills/codex)·docs·README 동기화 |


### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `2.2.0` | 모델 선택 제거. `## Model Selection` 섹션과 dispatch의 `model` 필드를 모두 삭제하고 전 역할을 세션 기본값으로 실행. 역할별 티어 지정은 Claude/Codex 두 버전이 갈리는 주된 지점이었는데(`"opus"`·`"haiku"` 리터럴 vs "가장 상위 모델"·"저가 티어" 서술), 실질 효과는 Final Reviewer 승격 하나였음. 티어가 사라지면서 죽은 분기가 된 `OVERWHELMED` 1단계("저가 티어 → 기본 티어 재디스패치")도 제거해 재시도를 컨텍스트 축소 1회로 단일화. 두 버전 diff 96줄 → 77줄, 남은 차이는 툴 바인딩(`Agent({})`/`tool_search`, `CLAUDE.md`/`AGENTS.md`, `Edit`·`Write`/`apply_patch`)뿐.<br><br>`Right-Size the Ceremony` 첫 문단에서 중복 문장 1개 제거 — "작은 변경도 큰 변경만큼 취약하다"는 첫 문장의 "변경 크기와 무관하게"를 다시 말한 것. 합리화 차단 근거(구조적 장치·해피패스 편향)는 유지.<br><br>`Handling BLOCKED`을 `Error Handling` 하위 `###`로 이동. Model Selection 삭제 때 하위 절이 `##`로 승격되며 Setup 앞에 그대로 남아, `blocked_reason`·`context.md`·`TASK_DIR`을 전부 전방 참조하는 위치였음 — 정의가 끝난 뒤로 내려가고 예산 표의 `See Handling BLOCKED`가 바로 아래를 가리킴. 티어 재시도 삭제로 남아 있던 고아 번호 `3.`도 산문으로 정리.<br><br>Setup 1의 `TDD_DIR` 정의를 `{PROJECT_ROOT}/.tdd-team` → `.tdd-team`(작업 디렉터리 기준)으로 변경. `PROJECT_ROOT`가 Setup 2에서야 잡히는데 Setup 1이 그 변수로 경로를 정의하고 정작 `mkdir`은 쓰지 않아, 모순을 해명하는 문단이 따로 붙어 있었음 — 정의를 고쳐 문단 자체를 제거하고, 남길 내용(`PROJECT_ROOT`는 에이전트가 `context.md`에서 절대 경로를 필요로 해 잡는 값)만 Setup 2 항목으로 이동.<br><br>Setup 4에서 배칭 규칙을 커버리지 하한 **앞**으로 이동. 하한이 먼저 나오는 탓에 "사이클이 폭증하지 않는다"는 해명 문단이 아직 나오지 않은 배칭 규칙을 가리키고 있었음 — 순서를 바꿔 문단을 삭제하고 비용 모델 한 문장만 하한 끝에 남김. 같은 원인으로 어긋나 있던 방향 지시어 정리: backstop이 control보다 먼저 나와 `the check above`가 실제로는 아래를 가리키던 것을 체크 이름으로 교체하고, `ALREADY_PASSES signal below` → `backstop`으로 변경.<br><br>오케스트레이터 역할 선언을 맨 앞(`Execution Rules`)으로 이동·추가. 정체를 밝히는 문장이 Setup 전체보다 뒤인 디스패치 규칙 블록에만 있어, 100줄 넘게 지시를 받은 뒤에야 자기 역할을 알게 되는 구조였음. 호칭도 정리 — 오케스트레이터를 가리키는 3인칭 2건(`the orchestrator explores…`는 한 문장 안에서 2인칭으로 바뀌던 자리, `enters the orchestrator's context`)을 2인칭으로 통일. `context.md` 템플릿과 디스패치 프롬프트 안의 3인칭은 독자가 에이전트라 그대로 둠.<br><br>스킬 전체 감사로 **서로 반대되는 지시 11건** 제거. `SKILL.md` — ⑴ fix 에이전트에게 findings를 직접 넘기라는 문장(경로만 넘긴다는 494줄·디스패치 표와 정반대) ⑵ 같은 계열인 `with the complete findings list` ⑶ 오케스트레이터가 판단할 수 없는 `REFACTOR — skip if GREEN output is already clean`(스킵은 REFACTOR 소관, 봉투에 판단 필드 없음) ⑷ `The last three lines`가 실제로는 Workspace Rules를 가리키던 것을 항목 이름으로 교체 ⑸ `TEST_CMD` 실행 조건에서 빠져 있던 wide blast radius 케이스 — 조건 나열을 Final Review 한 곳으로 일원화. `references/` — ⑹ `fix-agent`의 "quick, targeted check는 허용"(탐색 금지 규칙을 스스로 무력화) ⑺⑻ `green`·`red`의 "context.md에 없으면 더 읽어라"(같은 조건을 `BLOCKED`로 보내는 규칙과 충돌) ⑼ `refactor`의 skip 분기가 결과 기록(step 6)이 아닌 테스트 실행(step 5)을 가리키던 것 ⑽ `final-reviewer`가 받지 않는 입력 2개. ⑾ `Fixture Pattern` 섹션을 `green-agent.md` → `red-agent.md`로 이관 — 테스트 수정이 금지된 GREEN에게 테스트 데이터 작성법을 지시하고 있었음. `SKILL.md`·`references/` 6개(skills·codex)·docs 동기화 |


### 삭제

| Skill | 사유 |
|-------|------|
| `prd-creator` | `spec-creator`와 Purpose·Step 1·출력 구조(Domain Context & Invariants / Sub-task Decomposition / Complexity Guide)가 동일하고 트리거 5개가 충돌 — `spec-creator`가 "PRD 작성해줘"를 legacy 트리거로 이미 흡수하고 있어 통합 |

---

## 2026-09-18

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `2.1.1` | `context.md`의 Workspace Rules에 불변성 ID 사용 범위를 명시 — `INV-xxx`는 `.tdd-team/` 산출물 안에서만 쓰고 생산·테스트 코드의 주석·이름·메시지에는 넣지 않는다. 계획 문서(`plan-creator`)의 코드 스니핏이 가드 절에 `// INV-001` 주석을 다는 규약이라, 에이전트가 그 태그까지 실제 코드로 옮겨 적는 경로가 있었음. |

---

## 2026-09-15

### devlife-tdd

| Plugin | Version | Change |
|--------|---------|--------|
| `devlife` | `1.1.0` | `PreToolUse` 훅 `allow-tdd-artifact` 추가 — `tdd-team` 에이전트 간 소통용 `.tdd-team/**/*.md` 아티팩트의 권한 프롬프트를 생략한다. 기존에는 설치자가 각자 `settings.json`에 허용 규칙을 넣어야 했음. 훅 스크립트가 경로를 직접 검사하므로 그 외 경로는 평소 권한 흐름을 그대로 탄다. |

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `2.1.0` | 막힌 에이전트가 탐색 대신 에스컬레이션하도록 전환. `TDD_STATUS` 봉투에 `blocked_reason`(`MISSING_FACT`/`OVERWHELMED`) 추가, 디스패치 프롬프트에 스코프 펜스, Setup의 `context.md`는 이번 세션에서 확인한 사실만 기록. 기존 `BLOCKED` 처리는 3단계 모두 "에이전트가 버거워한다"를 전제해 컨텍스트를 줄여 재시도했는데, 정보가 없어 막힌 경우엔 없는 정보를 더 없게 만들어 보내는 셈이라 보고가 탐색보다 불리했음. `MISSING_FACT`는 오케스트레이터가 사실을 구해 `context.md`에 추가한 뒤 줄이지 않은 컨텍스트로 재디스패치하며 예산을 소모하지 않음. 실측 근거: 오케스트레이터가 수 초에 덤프할 스키마를 서브에이전트가 30분에 재구성(오답), import 한 줄 삭제에 37분. |

---

## 2026-09-11

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `2.0.0` | 에이전트 통신을 프롬프트 인라인 데이터에서 `.tdd-team/` md 파일 경유로 전환 — 컨텍스트·태스크·단계별 결과·리뷰를 파일로 주고받고 반환값은 `TDD_STATUS` 봉투(`phase`/`status`/`result_file`/`tests`/`verdict`/`findings`/`note`)만. 세션 재개 지원(태스크 수 무관하게 `session.md` 기록, fix·서킷 카운터 포함), 사이클 중 `context.md`·`task.md` 직접 수정 시 다음 단계부터 반영, 사이클별 산출물을 디버깅 기록으로 보존(`.git/info/exclude`로 추적 제외). 오케스트레이터의 반환 계약과 산출물 경로가 바뀌어 진행 중이던 기존 세션(구 경로 `docs/tdd/session-{feature}.md`)과는 호환되지 않음 아울러 태스크 분해 시 「이 태스크를 통과시키는 생산 코드 변경」을 먼저 답하게 해 Red가 될 수 없는 사이클을 목록 제시 전에 제거하고(기존 `ALREADY_PASSES` 신호는 백스톱으로 재규정), 테스트 실행 출력은 전체 콘솔 로그 대신 결과만 읽도록 제약하며, RED는 `TEST_COMPILE_CMD`로 컴파일을 먼저 통과시킨 뒤 테스트를 1회 실행하고 `ALREADY_PASSES` 판정을 기존 생산 코드를 겨냥한 테스트로 한정. 피드백 단위를 사이클로 고정 — 리뷰어 승인으로 사이클이 완료된 시점에만 1회 요청하고, 단계마다 피드백을 요구하는 프로젝트 지시도 사이클 단위로 이행(그 경우 자동 진행 모드는 제안하지 않음). 아울러 SKILL.md에 흩어져 있던 에이전트 내부 정책(REFACTOR 자동 스킵, 리뷰어 깊이, 테스트 이름 짓기, RED·REFACTOR의 자체 복구)을 각 reference로 돌리고 포인터만 남겨 오케스트레이터와 에이전트의 책임 경계를 정리. (breaking) |

---

## 2026-08-31

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.7.0` | 섹션 6에 `코드 스니핏` 슬롯을 템플릿에 추가. 기존에는 SKILL.md 산문에만 있어 누락되기 쉬웠음. 클래스 선언·필드에 더해 **메서드 본문까지 작성** — 호출 순서, 불변성 가드 절(`INV-xxx` 주석), 예외, 반환 형태가 드러나야 함. 로깅·트랜잭션 설정 등 부수 코드는 생략. 자체 검증 4번을 파일 테이블·스니핏·섹션 8 구현 항목 3자 대조로 확장하고, 스니핏 위치를 섹션 8로 잘못 지칭하던 검증 문구를 정정 |

---

## 2026-08-28

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `1.9.0` | 무한 루프 가능 지점 4곳에 예산 도입 — `NEEDS_FIX` 수정 2라운드, `BLOCKED` 시 컨텍스트 축소 재시도 1회, 결과 블록 누락 시 재디스패치 1회, GREEN 통과 실패 2회. 소진 시 한 번 더 시도하지 않고 사용자에게 판단을 넘김. 3사이클 연속 `NEEDS_FIX`면 서킷 브레이커로 사이클을 멈추고 불변성·태스크 분해를 재확인(반복 지적은 코드가 아니라 상류 문제인 경우가 대부분). 태스크 분해에 커버리지 하한 추가 — 불변성마다 어기는 케이스·바로 옆 지키는 케이스·규칙이 직접 언급하는 상태까지 **경계**를 짚고 클래스당 해피패스 1개(상한이 아니라 하한). TDD에서는 테스트 없는 엣지 케이스가 곧 미구현 동작이므로 테스트 수는 줄이지 않고, 비용은 배칭 규칙으로 사이클 수에서만 통제. Cycle/Final Reviewer도 한쪽만 검증된 불변성을 `PARTIAL`로 지적하도록 확장. 계획 문서의 `[REGRESSION]` 항목은 사이클이 아니라 Final Review 대상으로 처리. 피드백 주기는 1번 사이클만 무조건 게이트한 뒤 이후 진행 방식을 한 번만 질의. 태스크 4개 이상이면 세션 원장(`docs/tdd/session-*.md`)을 남겨 중단·압축 후 준비 단계 재실행을 방지. Cycle Reviewer에 탐색 금지(grep·glob 포함) 명시, Final Reviewer는 불변성↔테스트 양방향 대조로 `ORPHAN` 판정 추가. 기존 산문 압축으로 파일 순증 최소화 |

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.5.0` | Step 0 신설 — Brownfield/Greenfield 구분과 깊이 3단계(Minimal/Standard/Comprehensive) 판정 후 결과를 명시해 확인. 깊이 판정이 Step 1 탐색까지 실제로 이어지도록 Explore 요청 카테고리를 깊이별 표로 분기(Minimal은 대상 파일+직접 호출부 3개 카테고리, Standard/Comprehensive는 7개)하고, 카테고리당 상위 8개 상한과 `+N more` 요약을 강제. 카테고리 7은 도메인 테스트 인벤토리가 아니라 요구사항과 겹치는 동작을 검증하는 테스트로 한정하고, 스펙이 불변성을 확정한 경우 카테고리 6은 생략. 버그 수정에도 7항목 전수 탐색과 8개 섹션 전체를 돌리던 고정 비용을 제거. 질문 수를 깊이별 목표(2~4/5~8/8~12)로 전환하고, 답변 수집 후 모순 검사(범위·리스크·기술·일정) 및 회피성 답변 재질의 규칙 추가. 불변성에 고정 ID(`INV-001`)와 출처 태그(`[문서]`/`[사용자확인]`/`[코드추론]`) 부여 — 섹션 7이 ID를 참조하고 tdd-team이 그대로 이어받아 커버리지 대조가 판단이 아닌 조회가 됨. 자체 검증에 불변성 커버리지 항목을 더해 6개로 늘리고, 결과를 조용히 고치는 대신 보고하며 미해결 항목이 있으면 핸드오프 차단 |

---

## 2026-08-11

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `1.8.0` | REFACTOR 체크 조건에 클린 코드 냄새 3종 추가 — 함수가 한 가지 일만 하는지, 다른 클래스의 책임을 침범하는지(Feature Envy), 고수준/저수준 로직을 섞지 않고 한 단계씩만 추상화를 내려가는지. 기존 "10줄 초과" 규칙만으로는 잡지 못하던 케이스(짧지만 여러 책임을 겸하거나, 다른 객체의 데이터를 과도하게 다루는 메서드)를 보완. 글로벌 CLAUDE.md에 먼저 추가한 동일 체크리스트를 tdd-team의 REFACTOR 단계에도 명시적으로 박아 넣어, 서브에이전트가 전역 지침 상속 여부와 무관하게 항상 적용받도록 함. `references/refactor-agent.md`(skills/codex) 동기화 |

---

## 2026-07-29

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `1.6.0` | FIX 에이전트 배선 — SKILL.md가 3곳(사이클 `NEEDS_FIX`, Final Review 테스트 실패, 최종 `NEEDS_FIX`)에서 fix 에이전트를 호출하는데 프롬프트 파일 목록에도, dispatch 지시에도 `references/fix-agent.md`가 없어 fix 단계만 프롬프트 없이 실행되던 공백을 메움. 글로벌 스킬에만 존재하던 `fix-agent.md`를 `skills/`·`codex/skills/`로 편입하고, dispatch 블록은 `Fix Agent Dispatch` 섹션 1곳에만 두고 나머지 3곳은 참조하도록 배선(중복 서술 방지). 반환된 `FIX_RESULT`의 테스트 결과를 리뷰어 재실행 시 넘겨 같은 테스트 재실행을 막는 규칙도 명시 — 기존 "리뷰어는 보고된 결과를 신뢰" 원칙의 fix 경로 누락분. `SKILL.md`·`references/fix-agent.md`(skills/codex/global)·docs 동기화 |

## 2026-07-28

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.4.0` | 도메인 변화 지점 추상화 제안 추가 — Step 1에 variation point 스캔(enum/타입/채널 분기, 하드코딩된 정책값, 한 단계만 다른 중복 메서드)과 억지 추상화를 막는 **two-case rule**(케이스 2개 이상 또는 이번 요구사항이 두 번째일 때만 제안, 1개면 금지, 없으면 `해당 없음`), Step 2에 "그 축이 실제로 늘어나는지" 질문, Step 3.5에 근거 없는 항목 삭제 체크. 템플릿 섹션 0을 `0-1. Tidy First` + `0-2. 추상화 제안`(변화 지점/도메인 근거/제안 추상화/적용 여부)으로 분리 — 설계 결정이므로 Step 4 승인 전까지 적용 여부 보류, 반려 시 삭제, 승인 시 기존 케이스로 먼저 추출(`refactor`) 후 새 케이스 구현(`feat`). 판정 기준은 Step 1에만 두고 나머지 단계는 참조만 해 중복 서술 제거, Step 3.5 문구를 영어로 통일.<br><br>함께 진행한 군더더기 정리 — 기본 동작이라 지시가 필요 없는 항목 제거(파일명 지정 시 그대로 사용, "확인됨 → 다음 단계", 디렉토리 자동 생성, 일반 리팩터링 냄새 열거, 명확화 질문의 자명한 3개 사유), 중복 지시 축소(추측 금지 3→2회, 답변 대기 2→1회, `[NEW]`/`[REGRESSION]` 4→1회, "해당 없는 섹션 생략" 2→1회, 구현 승인 게이트 2→1회), frontmatter description의 트리거 3중 열거를 catch-all 규칙으로 통합(상시 로드되는 부분), `Chain` 주석을 README 워크플로우(`spec-creator` 포함)와 일치시킴. 전체 170줄 1683단어 → 161줄 1761단어. `SKILL.md`·`assets/plan-template.md`(skills/codex)·docs 동기화 |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `1.4.0` | 중복 서술 4곳 제거 — `Right-Size`의 mid-session 다운시프트 문단(Step 4와 동일), Setup 2 `Speed configuration` 블록(`--offline`·`clean` 금지는 이미 명령 템플릿과 phase 프롬프트에 있고, 웜업 빌드는 비용 절감이 아닌 이동), Setup 5 콜드스타트 설명, Final Review의 전체 스위트 비용 근거. 지시와 예외 조건은 모두 유지.<br><br>이 과정에서 드러난 정합성 오류 2건 수정 — ⑴ ORCHESTRATOR ONLY 규칙의 `Read` 금지가 Setup 5의 오케스트레이터 1회 탐색과 충돌해 제거(`Edit`/`Write`만 금지). ⑵ `red/green/refactor-agent.md`가 "전체 스위트는 Final Review에서 돈다"고 안내했으나 실제로는 스코프 실행이 기본 — "전체 스위트는 옵트인이므로 교차 클래스 파손 탐지를 여기에 의존하지 말 것"으로 교정 (minor 사유).<br><br>`red-agent.md` 규칙 보강 — 같은 규칙·다른 데이터는 `@ParameterizedTest` 하나로(다른 규칙은 항상 별도 메서드), `@Nested` 내부 클래스 식별자 영어화.<br><br>plan-creator 결합 제거 — 리뷰어들이 계획 문서의 `Section 2`/`Section 7`/`[NEW]` 태그를 조회하도록 되어 있어, SKILL.md가 공식 지원하는 "문서 없이 PRD로 시작" 경로에서 final reviewer의 관점 1번과 하드 규칙 2개가 통째로 무력화됐음. 리뷰어 입력을 문서 경로에서 **확정된 태스크 목록·불변성**으로 교체하고, Step 3은 특정 스킬 산출물이 아닌 요구사항 문서 일반(스펙·계획서·티켓·PRD)을 받도록 일반화. 문서에 불변성·태스크 목록이 이미 있으면 재도출 없이 채택. `SKILL.md`·`references/`(skills/codex/global)·docs·README 동기화 |
| `tdd-team` | `1.3.0` | 참조되지 않는 `references/agent-prompts.md` 제거 (skills/codex) — 프롬프트가 phase별 5개 파일로 분리된 뒤에도 갱신만 계속되던 고아 파일로, 어떤 SKILL.md도 읽지 않는데 제거된 옛 커밋 지시(`git add && git commit`)가 남아 최신 `refactor-agent.md`의 커밋 금지 규칙과 모순 상태였음. 같은 버전의 나머지 변경은 글로벌 스킬 병합 동기화라 CHANGELOG 기록 대상 아님 |

---

## 2026-07-27

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `md-to-html` | `1.1.0` | 변환 작업 전체를 서브에이전트(`general-purpose`)로 위임 — 메인 세션은 입력 경로 확정과 결과 경로 보고만 담당하고 `.md` 읽기·HTML 작성을 하지 않아 HTML 본문이 메인 컨텍스트에 쌓이지 않음. 붙여넣은 Markdown은 서브에이전트가 대화 컨텍스트를 상속하지 않으므로 스크래치패드에 `.md`로 먼저 저장하도록 명시, 여러 파일은 파일당 서브에이전트 병렬 dispatch, 후속 수정은 `SendMessage`로 동일 에이전트 재사용. 단 HTML 출력은 붙여넣은 경우에도 스크래치패드가 아닌 현재 작업 디렉토리에 저장 — 세션 임시 경로라 사용자가 결과물을 찾지 못함. Guardrails(메인 직접 작성 금지·경로 검증·덮어쓰기 사전 고지) 추가. `SKILL.md`(skills/global)·docs 동기화 |

---

## 2026-07-16

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.10.0` | 확인 절차 단축 — Step 4를 "설계 6섹션을 하나씩 발표하고 매번 승인"에서 "전체 설계를 한 메시지에 발표하고 1번만 확인"으로 변경(수정 요청 시 해당 섹션만 재발표). spec 문서까지의 왕복 확인이 약 10회 → 약 4회로 감소. 문서 작성·plan-creator 핸드오프 HARD-GATE는 유지. `SKILL.md`(skills/codex)·docs 동기화 |
| `plan-creator` | `1.2.0` | 계획 문서 저장 위치를 프로젝트 루트에서 `docs/plan/`로 변경(디렉토리 없으면 생성). `SKILL.md`(skills/codex)·docs 동기화 |
| `plan-creator` | `1.3.0` | Section 5에서 "패키지 위치" ASCII 트리 제거 — 다음 소비자 tdd-team이 Setup에서 패키지/디렉토리 레이아웃을 재스캔(`PROJECT_CONTEXT`)하므로 중복이고, 구현 전 추측성 트리라 stale 위험. 파일/역할 테이블·코드 스니핏은 유지. `SKILL.md`·`assets/plan-template.md`(skills/codex) 동기화 |

---

## 2026-07-15

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.9.0` | 자동 진행 제거 — Step 5 문서 작성과 Step 7 plan-creator 핸드오프를 "명시적 지시가 있을 때만" 수행하도록 변경(단계 확인은 작성/핸드오프 지시가 아님), HARD-GATE에 두 게이트 명시. Step 4→5 사이에 "우려 지점 계속 표면화 → 없으면 요약 후 진행 확인" 흐름 추가. 군더더기·중복 문장 정리(레거시 주석 제거, Principles에서 단계 재진술 제거, 새 가드레일 원칙 추가) — Step 5 필수 커버리지 체크리스트는 유지 |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `1.2.0` | 사이클 속도 개선 (두 축) — (1) RED/GREEN/REFACTOR가 매번 전체 테스트 스위트를 돌리던 것을 `TEST_SCOPED_CMD`(작업 중 테스트 클래스만 실행)로 교체, 전체 스위트는 Final Review에서 1회만 실행해 교차 클래스 회귀 확인, Setup에 빌드 데몬 워밍업·`--offline`·`clean` 금지 추가. (2) Setup에 "5. Capture Project Context" 단계 추가 — 오케스트레이터가 기능 영역을 1회만 탐색해 `PROJECT_CONTEXT` 블록(패키지 구조·테스트/픽스처 컨벤션·관련 타입 시그니처·도메인 앵커) 캡처, RED/GREEN/REFACTOR가 매번 코드를 재탐색하던 workflow를 `PROJECT_CONTEXT` 참조로 교체하고 dispatch 템플릿에 주입. `SKILL.md`(skills/codex/global)·`references`(red/green/refactor/agent-prompts)·docs 동기화 |

---

## 2026-07-06

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `plan-creator` | `1.1.0` | Step 1 코드 탐색 방식을 Claude용으로 수정 — Codex 전용 문구("Codex Explore 서브에이전트", "Do not use Claude Code Agent 문법")를 제거하고 Claude의 `Agent({ subagent_type: "Explore" })` 방식으로 교체. `codex/skills/plan-creator`는 기존 Codex 방식 그대로 유지 |
| `spec-creator` | `1.1.0` | Step 3.5 Spec Review 방식을 Claude용으로 수정 — `tool_search`로 Codex 서브에이전트를 찾던 방식을 `Agent({ subagent_type: "general-purpose" })`로 교체. `codex/skills/spec-creator`는 기존 방식 유지 |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `1.1.0` | "Codex Compatibility Rules" 섹션 및 RED/GREEN/REFACTOR/Cycle Reviewer/Final Reviewer 전 구간의 "Codex 서브에이전트", `tool_search`, `apply_patch`, `AGENTS.md` 언급을 제거하고 Claude의 `Agent({ subagent_type: "..." })` 방식과 `CLAUDE.md`로 교체. `codex/skills/tdd-team`은 기존 Codex 방식 유지. README·docs의 "Codex 호환" 설명도 함께 수정 |

### devlife-review

| Skill | Version | Change |
|-------|---------|--------|
| `pr-review` | - | 스킬 제거 — `skills/`, `docs/`, README.md `devlife-review` 테이블에서 삭제. 플랫폼(Bitbucket)·회사 조직(`ratel_pe`, `acuvue-*` 모듈)에 강하게 결합된 스킬이라 공개 마켓플레이스 레포에는 부적합하다고 판단. 글로벌 `~/.claude/skills/pr-review`는 개인 업무용으로 유지 (제거하지 않음). `devlife-review` 카테고리 자체는 유지되며 이제 `grill-me`만 포함 |
| `branch-review` | - | 스킬 제거 — `skills/`, `codex/skills/`, `docs/`, README.md 테이블에서 삭제, 글로벌 `~/.claude/skills/branch-review`도 함께 삭제 |

---

## 2026-07-03 (3)

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.7.0` | Step 1을 도메인 이해 확인 게이트로 전환 (기존 도메인 레이어 코드를 실제로 읽고 이해한 내용을 사용자에게 확인받은 후 진행), Step 2 체크리스트에 도메인 정합성·사이드이펙트 항목 추가, 설계 spec 템플릿에 Domain Impact 섹션(영향받는 기존 도메인 요소/충돌 및 해결 방식/예상 사이드이펙트) 추가, Step 6 셀프 리뷰에 도메인 정합성·사이드이펙트 근거 검증 항목 추가 |

---

## 2026-07-03 (2)

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.6.0` | Step 7·8 통합 — 문서 확인 후 명시적 '승인' 요구를 없애고, 수정 요청이 없으면 별도 확인 질문 없이 바로 plan-creator로 핸드오프 (프롬프트 왕복 1회로 축소) |

---

## 2026-07-03

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.5.0` | Step 2 질문 방식 변경 — 체크리스트 항목을 한 번에 하나씩 묻던 방식에서 한 메시지에 모아 묻는 방식으로 변경, 불명확한 항목만 개별 후속 질문 |

---

## 2026-07-02 (4)

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.4.0` | 설계 섹션 발표 단계 추가 (Step 4: Architecture / Components / Data Flow / Error Handling / Testing), 문서 템플릿 확장, 핸드오프 대상을 spec-creator → plan-creator로 변경, 문서명 "Brainstorming" → "Design Spec" |

---

## 2026-07-02 (3)

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.3.0` | 질문 언어를 한국어로 변경 (Ask in English → Ask in Korean) |

---

## 2026-07-02 (2)

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.2.0` | 대화 언어를 영어로 변경 (질문, 안내 메시지, 승인 프롬프트 전체) |
| `devlife-brainstorming` | `1.1.0` | Scope 분해 규칙 추가 (Step 1.5), 문서 저장 위치 변경 (`docs/brainstorming/YYYY-MM-DD-{topic}.md`), 사용자 리뷰 Gate 강화 (명시적 '승인' 필요), Step 7 Terminal State 명확화 |

---

## 2026-07-02

### devlife-planning

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-brainstorming` | `1.0.0` | 신규 추가 |
| `spec-creator` | `1.0.0` | 신규 추가 — brainstorming 문서 입력, 자동 검토 서브에이전트 |
| `plan-creator` | `1.0.0` | 워크플로우 체인 반영 (brainstorming → spec-creator → plan-creator), Codex Explore 서브에이전트 |
| `prd-creator` | `1.0.0` | 초기 버전 |
| `pdf-to-spec` | `1.0.0` | 초기 버전 |

### devlife-tdd

| Skill | Version | Change |
|-------|---------|--------|
| `tdd-team` | `1.0.0` | Codex 서브에이전트 기반으로 개편 — Cycle Reviewer, Final Reviewer 추가 |
| `test-driven-development` | `1.0.0` | 초기 버전 |

### devlife-review

| Skill | Version | Change |
|-------|---------|--------|
| `branch-review` | `1.0.0` | 설계 품질 평가 항목 업데이트 (Feature Envy, 유지보수성 체크 추가) |
| `pr-review` | `1.0.0` | 신규 추가 |
| `grill-me` | `1.0.0` | 초기 버전 |

### devlife-tools

| Skill | Version | Change |
|-------|---------|--------|
| `devlife-team-starter` | `1.0.0` | 초기 버전 |
| `devlife-codex` | `1.0.0` | 초기 버전 |
| `cmux` | `1.0.0` | 초기 버전 |
| `md-to-html` | `1.0.0` | 초기 버전 |

### 삭제

| Skill | 사유 |
|-------|------|
| `plan-grill` | plan-creator + grill-me 개별 사용으로 대체 |
| `spec-to-jira` | 미사용 |
| `spec-workflow` | 미사용 |
