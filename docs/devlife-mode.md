# devlife-mode

devlife 플러그인의 진입 스킬입니다. 사용자의 요청이 오면 어떤 스킬이나 playbook으로 보낼지 규칙표로 정합니다.
트리거 문구를 몰라도 "이 티켓 작업하자", "슬랙에 보낼 거 써줘"처럼 말하면 맞는 스킬로 갑니다. SessionStart 훅이 세션마다 이 스킬을 가리키는 안내 한 줄을 넣습니다.

## 언제 사용하나요?

- 개발 일을 시작할 때 (훅이 자동으로 안내)
- 어떤 스킬을 써야 할지 모를 때
- 쓰면서 쌓인 신호를 돌아보고 내 규칙표·playbook을 정리할 때 ("devlife 회고")
- 여러 단계 작업에 내 principle을 적용할 때 (자동)

> 질문, 조회, 한 단계로 끝나는 수정에는 스킬을 쓰지 않고 바로 답합니다.

## 트리거 문구

```
"devlife-mode"
"어떤 스킬 써야 해?"
"devlife 회고"
```

## 지키는 규칙

- 길만 정하고 일은 하지 않는다. 고른 스킬의 확인 지점과 CLAUDE.md 확인 지점을 건너뛰지 않는다
- 플러그인 밖 스킬(develop-flow)은 설치돼 있을 때만 고르고, 없으면 플러그인 안의 가장 가까운 스킬로 보낸다
- 사용자가 예라고 하기 전에는 playbook이나 규칙표 줄을 쓰지 않는다

## 실행 흐름

0. **principle 적용**
   - **끝났다고 말하기 전에 확인 (기본 principle)** — 모든 작업에 적용합니다. 끝났다, 고쳤다, 머지됐다, 동작한다고 말하기 전에 실제 결과를 봅니다. 실제 결과는 명령의 종료 코드와 출력 전체, 실행 중인 앱, git·PR 화면·DB 같은 원래 출처의 현재 상태입니다. 답에 그 근거를 적습니다. 컴파일 통과, 앞에서 한 보고, 잘린 출력은 근거가 아닙니다. 확인할 수 없으면 "미확인"이라고 쓰고 확인에 필요한 것을 적습니다.
   - **계획이 없으면 먼저 브리핑 (기본 principle)** — 계획 문서 없이 코드를 고치기 전에 `briefing`으로 작업 전 브리핑(할 일, 바꿀 곳, 끝의 기준)을 하고 승인을 기다립니다.
   - **끝나면 브리핑 (기본 principle)** — 사용자가 요청한 마지막 단계(커밋, PR, 머지, 배포)를 마치면 `briefing`으로 작업 후 브리핑을 합니다. 질문, 조회, 한 단계 수정에는 하지 않습니다.
   - **내 principle 읽기** — 두 단계 이상인 작업이면 `~/.claude/devlife/principles.local.md`를 읽습니다. "언제"가 맞는 principle은 파일 전체를 읽고 적용합니다. 답에는 결정을 바꾼 principle과 바뀐 결정을 한 줄씩 적습니다. 이번 세션에 사용자가 다르게 지시했으면 그 지시를 따르고, 어떤 principle을 따르지 않았는지 말합니다.
1. **내 규칙표 읽기** — `~/.claude/devlife/routing.local.md`가 있으면 먼저 읽습니다. 겹치면 내 규칙표가 이깁니다.
2. **playbook 확인** — `~/.claude/devlife/playbooks/`에 이 종류의 playbook이 있으면 그대로 따릅니다.

   플러그인은 기본 playbook 세 개를 줍니다. 단계는 할 일 목록에 옮긴 뒤 진행합니다.

   | playbook | 언제 | 단계 |
   |---|---|---|
   | `dev-work` | 동작을 추가하거나 바꿈, 두 단계 이상 | 계획(없으면 작업 전 브리핑) → 승인 후 끝까지 → `verify` → 요청한 마지막 단계까지 → 작업 후 브리핑 |
   | `bug-fix` | 동작이 틀림 | 재현 → 원인을 근거로 확인 → 실패 테스트(못 만들면 이유와 재현으로 대신) → 원인 수정 → 재현과 테스트로 확인 → 브리핑 |
   | `investigation` | 묻는 것에 답함, 바꿀 것 없음 | 질문을 확인 가능한 문장으로 → 원본에서 근거 수집 → 확인한 것과 못 한 것을 나눔 → 바꾸지 않고 멈춤 |

   - 개인 폴더에 같은 이름의 파일이 있으면 그 파일이 기본을 대신합니다. 첫 줄이 `extends: <이름>`이면 기본 playbook을 따르고 그 위에 개인 파일 내용을 덧붙입니다.
   - 기본에 없는 종류는 사용자가 직접 만들거나, 아래 "제안"으로 만듭니다.
3. **규칙표로 고르기**

   | 상황 | 스킬 |
   |---|---|
   | 뭘 만들지 아직 모호함 | `devlife-brainstorming` |
   | 여러 하위 작업으로 나뉘는 큰 기능 | `spec-creator` |
   | 요구사항 PDF | `pdf-to-spec` |
   | 작업 하나의 계획 | `plan-creator` |
   | 승인된 계획 폴더가 있고 PR까지 갈 일 | `develop-flow`(설치돼 있으면), 없으면 TDD 스킬(아래처럼 고름) → `verify` → `pr` |
   | 승인된 계획, TDD만 | `tdd-subagent` / `tdd-agent-team`(아래처럼 고름) |
   | 테스트만 쓰거나 고침 | `test-writing` |
   | 구현이 끝나 동작을 확인 | `verify` |
   | PR 올리기 | `pr` |
   | 결정을 남기거나 바꿈 | `decision-write` |
   | 내가 고친 것을 돌아보고 principle·체크리스트 만들기 | `rework` |
   | 다른 사람이 읽는 글 | `writing-check` |
   | 읽기 어려운 글 | `korean-ste` 읽기 방식 |
   | Codex에게 맡기기 | `devlife-team-starter` → `devlife-codex` |
   | cmux 제어 | `cmux` |
   | Markdown → HTML | `md-to-html` |
   | 동작 추가·변경, 위에 맞는 줄이 없음 | playbook `dev-work` |
   | 동작이 틀림 | playbook `bug-fix` |
   | 코드·데이터·동작에 대한 질문, 바꿀 것 없음 | playbook `investigation` |
   | 끝난 작업 브리핑 ("브리핑해줘") | `briefing` |
   | 그 밖의 일 | 스킬 없이 바로 처리 |

   **TDD 스킬 고르기** — 사용자가 "TDD 팀으로"처럼 방식을 이미 말했으면 묻지 않고 그대로 씁니다. 말하지 않았으면 넘기기 전에 둘 중 하나를 고르게 묻고, 하나에 추천을 붙입니다.
   - 태스크끼리 순서가 묶여 있으면 `tdd-subagent`를 추천합니다.
   - 서로 독립적인 태스크가 여러 개면 `tdd-agent-team`을 추천합니다.

4. **다음 단계 알려 주기** — 고른 스킬이 끝나고 다음을 묻지 않으면 규칙표의 "다음"을 한 줄로 알려 줍니다.
5. **신호 기록** — 아래 경우에 `~/.claude/devlife/signals.md`에 한 줄 남깁니다.

   | 신호 | 언제 | 문턱 | 제안 |
   |---|---|---|---|
   | `unrouted` | 규칙표에 없는 일을 두 단계 이상 처리 | 같은 종류 세 번째 | playbook 만들기 |
   | `misroute` | "아니 그거 말고 X로"라고 고침 | 같은 방향 두 번째 | 내 규칙표에 줄 추가 |
   | `skipped` | 스킬의 같은 단계를 거절하거나 건너뜀 | 회고 때 | 그 스킬 단계 변경 |
   | `used` | playbook·내 규칙표 줄을 씀 | 60일 동안 안 쓰임, 회고 때 | 지우기 |

6. **제안** — 세션 중에는 문턱을 넘은 순간 한 번만 묻습니다. 거절하면 `(declined)`를 붙이고 다시 묻지 않습니다. 나머지는 "devlife 회고" 때 한꺼번에 보여 줍니다.

## 개인 파일

```
~/.claude/devlife/
├── routing.local.md   ← 내 규칙표 (먼저 읽음, 맨 위에 문턱 설정)
├── signals.md         ← 신호 기록
├── playbooks/         ← 내 playbook (같은 이름이면 기본을 대신하거나 덧붙임)
├── principles.local.md ← principle 목록 (여러 단계 작업 시작 때 읽음)
├── principles/        ← principle 하나에 파일 하나 (rework가 씀)
├── checklists/        ← verify가 읽는 체크리스트
├── skills/            ← 스킬별 보충 파일 (예: briefing.local.md)
├── IMPOSSIBLE.md      ← 맡겼다가 못 끝낸 일 (briefing이 씀)
├── runs.md            ← 끝난 작업마다 한 줄 측정값 (briefing이 씀)
└── rework/            ← 되돌림 기록 (rework)
```

플러그인에는 들어가지 않고, 처음 기록할 때 만들어집니다.

## 관련 스킬

- [briefing](./briefing.md) — 작업 전·후 브리핑
- [rework](./rework.md) — 되돌림 기록에서 principle·체크리스트를 만듦
- [plan-creator](./plan-creator.md), [tdd-subagent](./tdd-subagent.md), [writing-check](./writing-check.md) — 규칙표가 가장 자주 보내는 스킬
