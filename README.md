# devlife-plugins

개발 워크플로우를 위한 Claude Code 스킬 모음입니다.  
기획 문서화, 계획 수립, TDD, 멀티 에이전트 협업 등 반복되는 개발 작업을 자동화합니다.

## Plugins

모든 스킬·에이전트·훅은 `devlife` 플러그인 하나로 배포됩니다. 아래 그룹은 용도별 분류입니다.  
스킬은 `devlife:{skill-name}`으로 호출합니다. 스킬별 상세 동작은 [`docs/{skill-name}.md`](docs/)를 참고하세요.

| Group | What it's for |
|-------|---------------|
| [`devlife-planning`](#devlife-planning) | 기획 문서화 — 브레인스토밍부터 Spec, 계획 문서까지 |
| [`devlife-tdd`](#devlife-tdd) | TDD 실행 — Red/Green/Refactor 자동화 (서브에이전트 순차 / agent teams 병렬), 테스트 작성 규칙 |
| [`devlife-tools`](#devlife-tools) | 유틸리티 — 진입 스킬(규칙표·기본 playbook으로 스킬 고르기), 작업 전·후 브리핑, 되돌림 기록으로 개인 principle 키우기, 검증·PR, 멀티 에이전트 환경, 마크다운 변환, 터미널 제어, 기술 문서 표현 통일, 글 점검 |

---

### devlife-planning

기획·문서화 워크플로우. 아이디어 브레인스토밍부터 기술 명세, 태스크 계획까지 커버합니다.

**워크플로우:** `devlife-brainstorming → spec-creator → plan-creator → tdd-subagent | tdd-agent-team`

#### Skills

| Skill | Version | Description |
|-------|---------|-------------|
| `devlife-brainstorming` | `1.10.1` | 대화로 아이디어의 what/why와 설계 결정을 정리해 승인된 설계 spec 문서로 만듦 |
| `spec-creator` | `1.1.1` | 대규모 기능 기술 명세 작성 — 도메인 컨텍스트·불변성·하위 태스크 S/M/L 분해 포함 |
| `plan-creator` | `2.2.0` | 코드를 탐색해 태스크 계획을 작업 폴더 `docs/spec/{티켓}-{slug}/`로 작성 — `plan.md`(무엇·어떻게 — Phase별 구현 대상 파일·코드 스니핏 포함)·`decisions.md`(왜) |
| `plan-write` | `1.5.0` | `plan.md` 작성·갱신 — 의도·범위(In/Out)·Phase별 목표와 완료 기준·검증·전제·용어·Backlog |
| `decision-write` | `1.1.1` | `decisions.md`에 결정을 `Dec-N`으로 덧붙여 기록 — 출처(누가 제안·선택)·영향도, 결정을 뒤집을 땐 사용자 승인 |
| `pdf-to-spec` | `1.0.0` | PDF 텍스트 추출(PDFKit + Vision OCR) → spec-creator 워크플로우 자동 실행 |

#### Hooks

| Hook | Event | Description |
|------|-------|-------------|
| `guard-decisions` | `PreToolUse` | `docs/spec/*/decisions.md`의 기존 Dec를 고치거나 지우는 변경은 사용자 승인을 받음 — 덧붙이기와 `[SUPERSEDED by Dec-N]` 표시만 그냥 통과 |

---

### devlife-tdd

TDD 실행 워크플로우. Red/Green/Refactor 사이클을 서브에이전트 순차 실행(`tdd-subagent`) 또는 agent teams 병렬 실행(`tdd-agent-team`)으로 자동화합니다.

#### Skills

| Skill | Version | Description |
|-------|---------|-------------|
| `tdd-subagent` | `3.4.0` | Red/Green/Refactor 서브에이전트를 순차 실행하는 TDD — 사이클마다 리뷰어 검수, 중단된 세션 재개 지원 |
| `tdd-agent-team` | `2.8.0` | RED·GREEN·REFACTOR 팀원이 공유 작업 목록으로 병렬 진행하는 TDD — 마지막에 도메인·테스트·설계 리뷰어 3명이 리뷰 |
| `test-writing` | `1.1.0` | 테스트 작성 규칙 — 무엇을 테스트할지, 한 테스트에 한 동작, 도메인 문장 이름, 계층별 테스트 전략 |

#### Agents

`tdd-agent-team`이 팀원으로 스폰하는 에이전트입니다. 직접 호출하지 않습니다.

| Agent | Description |
|-------|-------------|
| `tdd-red` | 태스크의 동작을 실패하는 테스트로 작성 |
| `tdd-green` | 실패하는 테스트를 통과시키는 최소 코드 작성 |
| `tdd-refactor` | 동작을 바꾸지 않고 프로덕션·테스트 코드 정리 |
| `tdd-reviewer` | 세션 전체를 도메인·테스트·설계 중 한 관점으로 최종 리뷰 |

#### Hooks

| Hook | Event | Description |
|------|-------|-------------|
| `allow-tdd-artifact` | `PreToolUse` | TDD 스킬이 주고받는 `_workspace/tdd-*/**/*.md` 파일의 권한 프롬프트 생략 |

---

### devlife-tools

유틸리티 스킬 모음. 진입 스킬, 되돌림 기록, 검증·PR, 멀티 에이전트 환경 구성, 마크다운 변환, 터미널 앱 제어, 기술 문서 표현 통일, 발행 전 글 점검을 담당합니다.

#### Skills

| Skill | Version | Description |
|-------|---------|-------------|
| `devlife-mode` | `1.3.0` | 진입 스킬 — 사용자의 요청을 규칙표로 맞는 스킬·playbook에 보냄, 기본 playbook(`dev-work`, `bug-fix`, `investigation`)과 내 playbook(같은 이름이면 대신하거나 `extends`로 덧붙임), 내 규칙표 우선, 신호 기록으로 playbook·규칙표 줄 제안, 여러 단계 작업에 내 principle 적용, 작업 전·후 브리핑 |
| `briefing` | `1.1.0` | 맡긴 작업 브리핑 — 계획 없이 고치기 전 4칸(할 일, 바꿀 곳, 끝의 기준, 결정할 것), 요청한 마지막 단계 뒤 6칸(요약, 바꾼 것, 계획과 다른 것, 확인, 결정, 다음을 위해), PR 본문 4칸 |
| `rework` | `1.0.0` | 모든 세션에서 사용자가 AI 결과를 고친 순간을 모아 분류(`claude -p`)하고, 2번 넘게 반복된 묶음을 검사·principle·체크리스트·routing·스킬 수정 중 가장 강한 자리로 제안해 승인한 것만 `~/.claude/devlife/`에 씀 |
| `verify` | `1.0.0` | 끝난 작업 검증 — GATE(빌드·테스트), 구현하지 않은 서브에이전트의 독립 검증, 로컬 체크리스트 리뷰, 조건별 통과·실패·미검증 보고 |
| `pr` | `1.1.0` | `git remote`로 GitHub(`gh`)·Bitbucket을 골라 PR 생성 — 본문은 `briefing` PR 모드(템플릿이 있으면 그 칸에), writing-check 점검, 확인 후 push·생성, 요청의 끝이면 작업 후 브리핑 |
| `devlife-team-starter` | `1.0.0` | cmux에 Codex 에이전트 pane 생성 — Claude + Codex 병렬 작업 환경 구성 |
| `devlife-codex` | `1.0.0` | Codex cmux pane에 태스크 전송 + 결과 파일 수집 (`devlifeteam/` 폴더) |
| `cmux` | `1.0.0` | Ghostty 기반 터미널 제어 — pane/workspace 관리, 브라우저 자동화, 알림, SSH, 마크다운 뷰어 |
| `md-to-html` | `1.1.0` | Markdown → 독립형 HTML 변환 (외부 CSS/JS 없음) — 서브에이전트 위임 실행 |
| `korean-ste` | `2.0.0` | 기술 문서용 통제 한국어(ASD-STE100 응용) — 읽기 방식은 읽기 어려운 글을 정해진 포맷(설명·작업 제안·조사 결과)에 다시 담고, 보낼 글 방식은 형태를 유지한 채 용어·말투·문장을 고침. 린터·포맷 검사 포함 |
| `writing-check` | `1.0.0` | 다른 사람이 읽는 글을 발행 전에 글 수준·문장 수준으로 점검하고 `korean-ste`로 표현을 통일한 뒤 바로 고침 — 최종본만 보여 줌 |

#### Agents

`verify`가 스폰하는 에이전트입니다. 직접 호출하지 않습니다.

| Agent | Description |
|-------|-------------|
| `checklist-reviewer` | 체크리스트 파일 하나로 diff의 위반을 찾아 결과 파일만 씀 — 코드는 고치지 않음 |

#### Hooks

| Hook | Event | Description |
|------|-------|-------------|
| `session-start` | `SessionStart` | 세션을 열 때·이어서 열 때·compact 뒤에 "개발 일은 devlife-mode를 먼저 읽는다"는 안내 한 줄을 넣음 |

---

## Installation

```bash
claude plugin marketplace add https://github.com/dlwnsgus777/devlife-plugins
claude plugin install devlife@devlife-plugins
```

업데이트:

```bash
claude plugin marketplace update devlife-plugins
claude plugin install devlife@devlife-plugins
```

새 세션부터 적용됩니다.

---

## License

MIT © [dlwnsgus777](https://github.com/dlwnsgus777)
