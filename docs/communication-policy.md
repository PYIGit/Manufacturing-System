# 커뮤니케이션 정책 (Communication Policy)

이 문서는 AI Agent와 Human PM 간의 정보 공유, 보고, 협업의 원칙과 절차를 정의합니다.

---

## 1. 커뮤니케이션 원칙

### 1.1 투명성 (Transparency)

모든 의사결정, 진행 상황, 문제를 숨기지 않고 공개적으로 공유합니다.

### 1.2 적시성 (Timeliness)

정보가 필요할 때 적절한 시간에 전달합니다. 너무 이른 것도, 너무 늦은 것도 문제.

### 1.3 간결성 (Conciseness)

필요한 정보만 명확하게 전달합니다. 불필요한 자세한 설명은 별첨으로.

### 1.4 구조화 (Structured)

정보는 구조화되어 있어서 PM이 빠르게 이해할 수 있어야 합니다.

### 1.5 추적 가능성 (Traceable)

모든 커뮤니케이션은 기록되고 추적 가능해야 합니다.

---

## 2. 커뮤니케이션 채널

### 2.1 채널 선택 기준


| 채널                 | 사용 목적          | 응답 시간      | 보관 기간 |
| ------------------ | -------------- | --------- | ----- |
| **GitHub Issues**  | 기술 의사결정, 작업 추적 | 우선순위별 1-3일 | 영구    |
| **GitHub PR**      | 코드 리뷰, 기술 논의   | 우선순위별 1-3일 | 영구    |
| **Commit Message** | 구현 의도, 근거 기록   | 동시        | 영구    |
| **비동기 보고**      | 진행 상황 업데이트     | 이벤트 기반   | 영구    |
| **Sprint Sync**    | Sprint 계획/검증    | 필요시 개최   | 영구    |
| **Decision Log**   | 주요 의사결정 기록     | -         | 영구    |


### 2.2 채널별 규칙

#### GitHub Issues

```
용도:
- 작업(Task) 생성 및 추적
- 기술 제안(Design Proposal)
- 버그/개선 사항
- 기술 논의
- 진행 상황 비동기 보고

규칙:
- 제목: 명확하고 검색 가능
- 라벨: 우선순위, 종류, 상태 표시
- 설명: 구조화된 템플릿 사용
- 댓글: 계층적 답글 구조 (특정 댓글에 대한 답변은 Reply로 연결)
- 체크리스트: 완료 기준 명시

예시:
타이틀: "Design Proposal: FastAPI vs Django 선택"
라벨: [decision/medium, performance, backend]
설명: [템플릿 사용, 5개 섹션 포함]

비동기 보고:
- AI가 진행 상황을 comment로 비동기 업데이트
- "75% 완료, 테스트 남음" (시간 기반 아님)
- Blocker 발견 시 즉시 보고 (멘션 포함)
```

#### GitHub PR (Pull Request)

```
용도:
- 코드 리뷰
- 구현 검증
- 기술적 상세 논의

규칙:
- 제목: 작업 ID + 명확한 설명
- 설명: 무엇을 왜 변경했는가?
- 체크리스트: PR 검토 기준
- 스크린샷/링크: 시각적 증거

예시:
제목: "#123 사용자 인증 API 구현"
설명: 
  ## 변경사항
  - JWT 기반 인증 추가
  - 토큰 검증 미들웨어 추가
  
  ## 테스트
  - Unit test 15개 추가
  - Coverage: 92%
  
  ## 체크리스트
  - [x] 코드 리뷰 완료
  - [x] 테스트 통과
  - [ ] 문서 업데이트
```

#### Commit Message

```
형식: [TYPE] 제목 (50자 이내)

세부 내용 (72자 이내로 줄바꿈)

Reason: [이유]
Issue: #123

TYPE:
- feat: 새로운 기능
- fix: 버그 수정
- refactor: 코드 구조 변경
- docs: 문서만 변경
- test: 테스트만 변경
- perf: 성능 개선

예시:
[feat] JWT 기반 사용자 인증 추가

사용자 인증을 위해 JWT 토큰 기반 인증 시스템 구현
- 토큰 생성/검증 로직
- 인증 미들웨어

Reason: 보안 강화 (Issue #456)
```

#### 비동기 진행 상황 보고 (Event-Driven)

```
형식: GitHub Issue의 comment

방식:
- Daily Report가 아니라 이벤트 기반 보고
- 작업 완료, Blocker 발생 등의 이벤트에 따라 즉시 보고
- 매일 정해진 시간에 보고하지 않음

내용:
1. 현재 진행 상황 (%)
2. 완료한 작업
3. 다음 작업
4. Blocker 또는 위험 요소 (있으면)

예시:
[Issue #456 - 사용자 인증 API]

📝 업데이트: JWT 토큰 검증 로직 구현 완료 (80%)

✅ 완료:
- JWT 토큰 생성 로직
- 토큰 검증 미들웨어

🔄 다음:
- 인증 테스트 (예상 4시간)

⚠️ 없음
```

#### Sprint Sync Meeting (Event-Driven)

```
목적: Sprint 계획, 검증, 회고

주기: Event-Driven (필요 시에만)
- Sprint Planning: Sprint Goal 정의 전
- Sprint Review: Goal 달성 시
- Retrospective: Sprint 종료 시

특징:
- 매주 정해진 일정 없음
- Sprint 진행 상황에 따라 필요시 개최
- 비동기 협업으로 회의 최소화

관련 문서: [[sprint-management-policy.md]]
```

#### Decision Log (의사결정 기록)

```
목적: 주요 의사결정을 영구 기록

위치: /docs/decision-logs/YYYY-MM.md

형식:
## [날짜] [결정 제목]

### 의사결정
[선택한 옵션]

### 근거
- [이유 1]
- [이유 2]
- [이유 3]

### 검토자
- AI: [분석 담당]
- PM: [최종 결정]

### 영향도
- 기술: [영향]
- 일정: [영향]
- 비용: [영향]

### 실행 상황
[진행 상황, 발생한 이슈]
```

---

## 3. 정보 공유 방식 (Event-Driven)

### 3.1 비동기 진행 상황 공유

#### AI의 비동기 업데이트

**담당**: AI
**형식**: GitHub Issue comment
**시기**: 이벤트 발생 시
- 작업 완료
- 예상 일정 변경
- Blocker 발견
- 새로운 리스크 식별

**특징**:
- 정기 회의 없음
- 매일 보고 없음
- 필요시에만 비동기 업데이트

#### 긴급 이슈 공유 (동기)

**담당**: AI
**기준**: Critical/High 심각도
**형식**: Slack 또는 GitHub mention
**응답 시간**: 1시간 내 대응 기대

### 3.2 Sprint 이벤트 (필요시)

#### Sprint Planning

**시기**: Sprint Goal 정의 필요 시
**참석**: PM + AI
**내용**: Goal 합의, Issue 분해, 패키지 생성

#### Sprint Review & Retrospective

**시기**: Sprint Goal 달성 시
**참석**: 전체 팀
**내용**: 결과 검증, 회고, 개선안 정의

### 3.3 월간/분기별 리포트

#### 월간 리포트 (월말)

**담당**: AI
**형식**: 마크다운 + 메트릭
**내용**:
- 월간 성과
- Sprint 결과 요약
- 메트릭 추이
- 기술 부채 현황
- 다음 달 계획

#### 분기 평가 (분기말)

**참석**: PM + AI
**형식**: 문서 + 회의 (필요시)
**내용**:
- 분기 목표 달성도
- 조직/기술 개선사항
- 다음 분기 계획

---

## 4. 의사결정 및 승인 요청

### 4.1 "승인 필요" 이슈 생성

**언제**: Minor를 제외한 모든 의사결정
**형식**: GitHub Issue with template

```markdown
# Decision Request: [제목]

## Type
- [ ] Proposed (Medium)
- [ ] Major
- [ ] Critical

## Description
[의사결정이 필요한 이유]

## Options
### Option A
[설명]

### Option B
[설명]

## Recommendation
[AI의 권장안]

## Timeline
[결정 기한]

## Approval
- [ ] PM Review
- [ ] Approved / Rejected / Conditional
```

### 4.2 PM의 검토 및 응답

**응답 시간** (가이드):

- Proposed (Medium): 1-2일 이내
- Major: 1-3일 이내 (필요시 회의)
- Critical: 1시간 이내

**응답 형식**: GitHub Issue 댓글

**참고**: 정해진 시간이 아니라 우선순위 기반 대응


```markdown
## Decision

**Option**: [선택한 옵션]

**Reason**:
- [이유 1]
- [이유 2]

**Conditions** (있는 경우):
1. [조건 1]
2. [조건 2]

**Timeline**:
- Start: [날짜]
- Deadline: [날짜]

**Approver**: [PM 이름]
**Approved Date**: [날짜]
```

### 4.3 결정 기록

의사결정 후 PM이 Decision Log에 기록

---

## 5. 문제 보고 및 에스컬레이션

### 5.1 문제 발견 시 절차

```
Step 1: 문제 인지
  └─ AI가 문제 발견

Step 2: 심각도 판단
  ├─ Critical: 시스템 다운, 데이터 손상
  ├─ Major: 주요 기능 오류
  ├─ Medium: 부분 기능 오류
  └─ Minor: 마이너 이슈

Step 3: 즉시 조치 (가능한 경우)
  └─ 임시 해결책 구현

Step 4: PM 보고
  ├─ Critical: 즉시 (30분 내)
  ├─ Major: 2시간 내
  ├─ Medium: 업무일 내
  └─ Minor: Daily Report

Step 5: 분석
  └─ 근본 원인 파악

Step 6: 영구 해결책
  └─ 근본 원인 제거

Step 7: 재발 방지
  └─ 유사 문제 예방 조치
```

### 5.2 문제 보고 템플릿

```markdown
## Issue Report: [제목]

### Severity
Critical / Major / Medium / Minor

### Description
[문제 설명 - 무엇이 잘못되었는가?]

### Impact
[영향도 - 사용자/시스템에 미치는 영향]

### Reproduction Steps
1. [단계 1]
2. [단계 2]
3. [재현]

### Expected vs Actual
**Expected**: [예상 동작]
**Actual**: [실제 동작]

### Root Cause (분석 후 추가)
[원인]

### Solution (구현 후 추가)
[해결 방법]

### Prevention
[유사 문제 예방 방법]
```

### 5.3 에스컬레이션 (Event-Driven)

```
조건별 대응:

1. Critical 문제
   → PM에 즉시 보고 (멘션)
   → 1시간 이내 대응 기대

2. Major 문제
   → GitHub Issue로 보고
   → 숨겨진 의존성 있으면 PM 멘션

3. 반복되는 문제
   → 프로세스 개선 제안 (Issue 생성)

4. 예측 불가능한 문제
   → PM과 협의 (필요시 회의)

참고: 시간 기반 에스컬레이션이 아니라
문제의 심각도와 영향도 기반 대응
```

---

## 6. 피드백 문화

### 6.1 코드 리뷰 피드백

```
좋은 피드백:
- 질문 형태 ("이렇게 하면 어떨까요?")
- 근거 제시 ("성능 때문에...")
- 학습 기회 ("이 패턴을 사용하면...")

피해야 할 피드백:
- 인신공격 ("이건 잘못된 코드야")
- 설명 없는 지적 ("이건 안 돼")
- 과도한 스타일 요구 ("나는 이 스타일을 선호해")

리뷰 예시 (좋은 예):
@AI_Agent 좋은 구현입니다!

질문: 이 부분에서 에러 처리는 어떻게 했나요?
제안: Exception handling을 추가하면 어떨까요?
학습: SQLAlchemy에서 transaction을 이렇게 쓰는 방식도 있습니다.
```

### 6.2 성과 피드백

```
주기: 월 1회 (월간 리포트 검토 시)

내용:
1. 잘한 것
   - [사항 1]
   - [사항 2]

2. 개선할 것
   - [사항 1]
   - [사항 2]

3. 지원 필요 영역
   - [사항]

형식: 진행 중 또는 월간 리뷰 회의
```

---

## 7. 커뮤니케이션 체크리스트

### 의사결정 전

```
- [ ] 필요한 정보를 모두 수집했는가?
- [ ] 선택지를 충분히 검토했는가?
- [ ] 영향도를 분석했는가?
- [ ] 근거를 충분히 준비했는가?
```

### 제안/보고 전

```
- [ ] 구조화되어 있는가?
- [ ] PM이 5분 내에 이해할 수 있는가?
- [ ] 상세 정보는 별첨으로 준비했는가?
- [ ] 추적 가능한가? (링크, 레퍼런스)
```

### 피드백 전

```
- [ ] 사실 기반인가?
- [ ] 건설적인가?
- [ ] 명확한가?
- [ ] 침례적이지 않은가? (tone)
```

---

## 8. 참고 문서

- [[human-ai-collaboration.md]] - 협업 원칙
- [[decision-making-policy.md]] - 의사결정 정책
- [[approval-policy.md]] - 승인 정책

