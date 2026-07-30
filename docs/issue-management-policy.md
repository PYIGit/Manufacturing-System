# Issue &amp; Sprint 관리 정책 (Issue &amp; Sprint Management Policy)

이 문서는 GitHub Issues를 중심으로 한 프로젝트 관리, Sprint 운영, AI와 PM의 협업 방식을 정의합니다.

---

## 1. Issue 기반 개발 철학

### 1.1 왜 Issue 중심인가?

```
Benefits:
1. 추적 가능성
   - 모든 작업이 기록됨
   - 과거 결정과 이유를 추적 가능
   - 진도 추적 용이

2. 투명성
   - 누가 뭐 하고 있는지 명확
   - 블로킹 요소 식별 용이
   - 우선순위 공유

3. 협업
   - Issue를 통해 논의
   - 결정 이력 남음
   - 지식 공유

4. 자동화
   - 라벨로 자동 분류
   - 스크립트로 자동 처리
   - 메트릭 수집 용이
```

### 1.2 Issue의 종류

```
1. Feature
   - 새로운 기능 구현
   - 예: "사용자 로그인 기능"

2. Bug
   - 기존 기능의 버그 수정
   - 예: "로그인 후 세션이 유지되지 않음"

3. Refactoring
   - 코드 구조 개선 (기능 변화 X)
   - 예: "User 모델 리팩토링"

4. Research
   - 기술 조사 및 검증
   - 예: "FastAPI vs Django 성능 비교"

5. Documentation
   - 문서 작성/개선
   - 예: "API 문서 작성"

6. Technical Debt
   - 기술 부채 상환
   - 예: "테스트 커버리지 75% → 85%"

7. Improvement
   - 프로세스/도구 개선
   - 예: "CI/CD 배포 자동화"
```

---

## 2. Issue Lifecycle

### 2.1 상태 정의

```
Open (열림)
  ├─ Analysis (분석 중)
  ├─ Ready (구현 준비 완료)
  └─ In Progress (진행 중)
       ├─ Review (리뷰 중)
       ├─ QA (테스트 중)
       └─ Done (완료됨)
            └─ Closed (종료됨)
```

### 2.2 상태별 상세

#### Open

```
상태: 새로 생성되거나, 할당자가 없는 상태

언제: Issue 생성 직후
조건: PM의 초기 검토 전
담당: PM (할당 및 우선순위)
행동: 다음 상태 결정

체크리스트:
- [ ] 설명이 명확한가?
- [ ] 우선순위를 설정할 수 있는가?
- [ ] 추정 일정을 할 수 있는가?

참고: PM은 이벤트 기반으로 검토 (특정 일정 아님)
```

#### Analysis

```
상태: PM이 상세 분석 중

언제: Issue 할당 후, AI가 작업 시작 전
조건: DoR 검증 완료 시까지
담당: PM + AI (요구사항 분명 확인)
행동: DoR 검증

체크리스트:
- [ ] 요구사항이 명확한가?
- [ ] Acceptance Criteria가 정의되었는가?
- [ ] 예상 소요 시간?
- [ ] 의존성 있는가?

참고: 상태 전환은 DoR 충족 시 (시간 기반 아님)
```

#### Ready

```
상태: 구현을 시작할 준비 완료 (DoR 충족)

언제: Analysis 완료 후
조건: Sprint Planning에서 선정될 때까지
담당: PM + AI
행동: Sprint에 포함될 준비

체크리스트:
- [ ] DoR 100% 충족
- [ ] 아키텍처 설계 완료
- [ ] 예상 범위 명확

참고: Sprint Planning 이벤트 발생 시 다음 상태로 전환
```

#### In Progress

```
상태: AI가 구현 중

언제: Sprint에서 선정 및 PM 승인 후
조건: 구현 완료 또는 Blocker 발생 시까지
담당: AI (구현)
행동: 비동기 진도 보고, 피드백 받기

진행 상황 표시:
- "75% 완료, XX 남음" (Issue comment로 비동기 보고)
- 예상 완료 시점 업데이트
- Blocker 발생 시 즉시 보고

참고: Daily Standup 없음 (비동기 보고 방식)
```

#### Review

```
상태: 코드 리뷰 중 (PR 생성)

언제: In Progress에서 PR 생성 후
조건: PM 리뷰 완료 및 Approval 시까지
담당: PM (리뷰)
행동: 피드백 및 승인

체크리스트:
- [ ] 요구사항 만족?
- [ ] DoD 달성?
- [ ] 테스트 충분?

참고: PM은 PR 생성 감지 후 이벤트 기반으로 리뷰 시작
```

#### QA

```
상태: 최종 테스트/검증 중

언제: Review 완료 후 (PR Merged)
조건: 모든 테스트 및 검증 완료 시까지
담당: PM (검증) + AI (테스트 수행)
행동: 최종 배포 준비

체크리스트:
- [ ] 자동 테스트 통과?
- [ ] 수동 테스트 통과?
- [ ] 성능 기준 달성?
- [ ] 문서 업데이트?

참고: PR 머지 후 자동으로 다음 단계 시작 가능
```

#### Done

```
상태: 구현 및 검증 완료, 배포 준비 완료

언제: QA 통과 후
기간: 배포 대기 상태
담당: PM (배포 승인)
행동: 배포 또는 다음 배포 일정에 포함
```

#### Closed

```
상태: 배포 완료 및 안정화 확인

언제: 배포 후 모니터링 기간 경과
조건: 모니터링에서 이상 없음 확인 시
담당: AI (모니터링) + PM (확인)
행동: Issue 종료

참고: 모니터링 기간은 기능 특성에 따라 결정 (일반적 1-24시간)
```

### 2.3 상태 전환 규칙

```
정상 흐름:
Open → Analysis → Ready → In Progress → Review → QA → Done → Closed

특수한 경우:

1. 보류 (Hold)
   원인: 의존성, 정보 부족 등
   대응: 해결 후 다시 진행
   
2. 재오픈 (Reopen)
   원인: QA 불합격 또는 버그 발견
   대응: 다시 In Progress로 돌아감
   
3. 취소 (Cancelled)
   원인: 우선순위 변경, 스코프 삭제
   대응: 종료, 이유 기록
```

---

## 3. Issue 생성 및 관리

### 3.1 Issue 생성 조건

#### PM이 생성하는 경우 (주도권)

```
✓ 새로운 기능 요청 (외부/내부)
✓ 버그 리포트
✓ 개선 제안
✓ 프로젝트 레벨 결정
```

#### AI가 생성하는 경우 (자율)

```
✓ 기술적 개선 제안
✓ 문서 작업 (누락, 오류)
✓ 리팩토링 필요 영역
✓ 기술 부채 항목
✓ 블로킹 이슈 해결
```

#### AI가 생성하지 않는 경우

```
✗ 비즈니스 레벨 결정 (PM이 함)
✗ 우선순위 변경 (PM이 함)
✗ 프로젝트 범위 변경 (PM이 함)
```

### 3.2 Issue 작성 템플릿

```markdown
## Title
명확하고 검색 가능한 제목

## Type
- [x] Feature
- [ ] Bug
- [ ] Refactoring
- [ ] Research
- [ ] Documentation
- [ ] Technical Debt
- [ ] Improvement

## Priority
- [x] P1 (Critical - 즉시)
- [ ] P2 (High - 이번 스프린트)
- [ ] P3 (Medium - 다음 스프린트)
- [ ] P4 (Low - 백로그)

## Description
### Problem / Goal
문제점 또는 목표를 명확히

### Acceptance Criteria
- [ ] 요구사항 1
- [ ] 요구사항 2
- [ ] 요구사항 3

### Technical Details
기술적 고려사항 (있으면)

### Estimated Effort
- Effort: 16시간 (예상)
- Effort로 우선순위 조정 (너무 크면 분할)

### Dependencies
- Issue #123 완료 필요
- API 문서 필요

### Related Issues
- Closes #456 (이 이슈로 해결)
- Related to #789
```

### 3.3 Issue 라벨

```
우선순위:
- p1-critical (즉시, 이번 스프린트)
- p2-Major (이번 스프린트)
- p3-medium (다음 스프린트)
- p4-Minor (백로그)

상태:
- status-open (열림)
- status-analysis (분석 중)
- status-ready (준비 완료)
- status-in-progress (진행 중)
- status-review (리뷰 중)
- status-qa (테스트 중)
- status-done (완료)

종류:
- type-feature (기능)
- type-bug (버그)
- type-refactoring (리팩토링)
- type-research (조사)
- type-documentation (문서)
- type-tech-debt (기술 부채)

도메인:
- domain-backend (백엔드)
- domain-frontend (프론트엔드)
- domain-ml (머신러닝)
- domain-infra (인프라)

기타:
- help-wanted (도움 필요)
- good-first-issue (신규자용)
- blocked (블로킹됨)
- duplicate (중복)
- wontfix (수정 안 함)
```

---

## 4. AI와 Issue 관리

### 4.1 AI의 Issue 관리 책임

```
1. Issue 생성
   - 기술적 개선 제안
   - 버그 발견
   - 문서 필요
   → Issue 생성 후 PM에 알림

2. Issue 업데이트
   - 진도 업데이트 (매일)
   - "75% 완료, 테스트 남음"
   - 예상 완료 일정 갱신

3. Issue 코멘트
   - 기술적 논의
   - 해결책 제시
   - 위험 요소 공유

4. PR 링크
   - PR 생성 시 Issue와 자동 링크
   - "Closes #123" 형식
```

### 4.2 Issue Escalation (우선순위 상향)

#### 언제 Escalate 하는가?

```
1. 블로킹 위험
   - 다른 작업을 기다리고 있음
   - 스프린트 완료 불가능

2. 긴급 버그
   - 프로덕션 이슈
   - 사용자 영향도 높음

3. 위험 요소 발견
   - 예상 비용 증가
   - 기술적 문제 발견

Action:
- PM에 즉시 알림
- 우선순위 조정 요청
- 대응 방안 논의
```

### 4.3 Sub-Issue (세부 작업)

```
언제 생성하는가?
- 큰 Issue를 여러 작업으로 분해
- 병렬 작업 가능하게 분리

예:
Parent: "사용자 인증 기능 (20시간)"
  ├─ Sub: "JWT 토큰 구현 (6시간)"
  ├─ Sub: "인증 미들웨어 (4시간)"
  ├─ Sub: "단위 테스트 (6시간)"
  └─ Sub: "문서 작성 (4시간)"

규칙:
- Parent 완료 = 모든 Sub 완료
- Sub가 3개 이상이면 분할 검토
```

---

## 5. Sprint 관리

### 5.1 Sprint 주기

Sprint는 시간 기반이 아니라 **Goal 기반**으로 관리됩니다.

[[sprint-management-policy.md]]를 참고하세요.

기본 원칙:
- Sprint = 비즈니스 목표를 달성하기 위한 작업 단위
- 기간 = 목표 달성 시까지 (1일 ~ 3주+)
- 일정이 아니라 상태 기반 진행
- Event-Driven 방식으로 협업

### 5.2 Sprint Planning

#### 목표 (Goal)

```
"이번 Sprint의 목표는?"
- 명확한 목표 1-2개
- 비즈니스 가치 있는 목표
- 달성 가능한 목표

예:
- "사용자 인증 기능 완료"
- "성능 20% 개선"
- "테스트 커버리지 80% 달성"
```

#### Backlog 선정

```
프로세스:
1. PM이 우선순위 정렬 (이미 할 예정)
2. 상위 이슈부터 확인
3. "이번 스프린트에 할 것?"
   - Ready 상태?
   - 의존성 완료?
   - 용량 있는가?
4. 선정된 이슈 → Sprint 할당
```

#### 용량 계산

```
공식: 스프린트 용량 = 총 근무시간 × 주당 생산 비율 - 여유

예:
- 2주 × 40시간/주 = 80시간
- 생산 비율 = 85% (회의, 관리 등)
- 여유 = 10% (예상 못한 일)
- 실제 용량 = 80 × 0.85 × 0.9 ≈ 61시간

분배:
- AI: 55시간 (구현)
- PM: 6시간 (리뷰, 테스트)
- 비상: 10시간 (예상 못한 일)
```

#### Issue 선정 규칙

```
선택:
- 상위 우선순위부터 선택
- 용량 80% 달성할 때까지
- 20% 여유 유지

제외:
- Ready 상태 아님 (Analysis 상태)
- 의존성 미완료
- 너무 큼 (분할 먼저)

결과:
- Sprint Backlog 확정
- Burndown 계산
- 팀과 공유
```

### 5.3 Sprint 진행

Sprint 진행 중 AI의 보고 및 협업:

#### 비동기 진도 보고

```
AI가 진행 상황을 비동기로 보고:
1. Issue comment로 진도 업데이트
   - "75% 완료, XX 남음"
   - 예상 완료 시점
   - 새로운 리스크 발견

2. Blocker 발생 시 즉시 보고
   - Issue에 "blocked" label 추가
   - PM 또는 관련 팀에 멘션
   - 1시간 내 대응 기대

3. 의존성 상태 보고
   - 의존하는 Issue 완료 시 알림
   - 다음 단계 준비 완료 알림

특징:
- Daily Standup 없음 (비동기 방식)
- 시간 기반 회의 없음 (이벤트 기반)
- Burndown은 Issue 자동화로 시각화
```

#### Issue 상태 업데이트

```
자동 또는 수동 업데이트:
- 진도 변화 시 Issue comment 추가
- 상태 변경 시 라벨 업데이트
- 의존성 완료 시 자동 알림

예:
- "80% 완료, PR 검토 대기"
- "Backend API 완료 대기 중"
- "Blocker: 외부 API 문서 필요"
```

### 5.4 Sprint Review

```
목표: "계획했던 것을 완료했는가?"

절차:
1. 완료 이슈 검증 (PM)
   - DoD 충족?
   - AC 만족?
   - 배포 준비?

2. 미완료 이슈 검토
   - 왜 못 했는가?
   - 다음은?
   - 학습점?

3. 메트릭 확인
   - Velocity (완료한 것)
   - Coverage (테스트)
   - Performance
   - Bugs

4. 최종 승인
   - "배포 승인합니다"
   - 또는 "더 작업 필요"
```

### 5.5 Sprint Retrospective

```
목표: "더 잘할 수 있을까?"

항목:
1. 잘한 것 (Keep)
   - 계속 할 것
   - 장점 유지

2. 개선할 것 (Improve)
   - 문제점
   - 근본 원인
   - 개선책

3. 시도할 것 (Try)
   - 새로운 것
   - 실험할 것
   - 기대 효과

결과:
- 개선 항목 3-5개 정의
- 다음 스프린트에 적용 (또는 백로그 추가)
- 모든 팀과 공유
```

---

## 6. GitHub Project (보드) 운영

### 6.1 Project 구조

```
4가지 View:

1. Backlog (백로그)
   - 모든 미할당 이슈
   - 우선순위 정렬
   - Ready 여부 표시

2. Sprint (현재 스프린트)
   - Open → Closed 상태별 칼럼
   - 진도 시각화
   - Burndown 차트

3. Release (릴리스)
   - 특정 버전의 모든 이슈
   - 배포 준비 확인
   - 체크리스트

4. Backlog (장기)
   - 3개월+ 이후
   - 우선순위만 표시
   - 세부 정의는 나중
```

### 6.2 칼럼 구조 (Sprint Board)

```
Open
  └─ 새로 시작할 이슈
  
Analysis
  └─ PM이 분석 중
  
Ready
  └─ 구현 준비 완료
  
In Progress
  └─ AI가 개발 중
  
Review
  └─ PR 코드 리뷰 중
  
QA
  └─ 테스트 검증 중
  
Done
  └─ 배포 준비 완료
  
Closed
  └─ 배포 완료 (24시간 경과)
```

### 6.3 보드 관리

```
자동화:
- PR 생성 → Review 칼럼
- PR 머지 → Done 칼럼
- Issue close → Closed 칼럼

수동 관리:
- 상태 라벨 업데이트
- 진도 정보 추가
- 우선순위 조정

정기 정리:
- 주간: 상태 동기화
- 월간: 스팸 제거, 구조 검토
```

---

## 7. Milestone 관리

### 7.1 Milestone 정의

```
프로젝트 단위:
- "v1.0 User Authentication" (목표 달성까지)
- "v1.1 Payment Integration" (목표 달성까지)
- "v2.0 Performance Optimization" (목표 달성까지)

각 Milestone:
- 비즈니스 목표
- 포함 이슈
- 성공 기준
- 예상 범위 (참고만)

참고: 실제 기한은 유연 (예상은 제시하지만 고정하지 않음)
```

### 7.2 진도 추적

```
Milestone 페이지:
- 이슈 완료율 (%)
- 예상 완료 일정
- 위험 요소
- 블로킹 이슈
```

---

## 8. 메트릭 및 리포팅

### 8.1 추적 메트릭

```
주간:
- Velocity (완료한 스토리 포인트)
- Lead time (생성 → 완료)
- Cycle time (시작 → 완료)
- PR review time (PR 생성 → 머지)

월간:
- Burn rate (목표 대비)
- Bug escape rate (배포 후 버그)
- Automation rate (자동화된 테스트 비율)

분기:
- 예측 정확도 (계획 vs 실제)
- 품질 개선 추세
- 팀 생산성 추세
```

### 8.2 리포팅

```
주간 리포트:
- Sprint 진도 (Burndown)
- 완료한 것
- 미완료 이유
- 위험 요소

월간 리포트:
- Velocity 추이
- 버그 현황
- 기술 부채 현황
- 개선점

분기 보고:
- 전체 성과
- 메트릭 개선
- 팀 역량 평가
```

---

## 9. Issue 예시

### 예시 1: Feature Issue

```markdown
## Feature: 사용자 로그인 구현

### Type
- [x] Feature
- [ ] Bug
- [ ] Refactoring

### Priority
- [x] P2 (High)

### Description
사용자가 이메일과 비밀번호로 로그인할 수 있어야 한다.
JWT 토큰을 받으면 이후 요청에서 인증된 상태 유지.

### Acceptance Criteria
- [ ] /api/login POST 엔드포인트 구현
- [ ] 유효한 자격증명 → JWT 토큰 반환
- [ ] 무효한 자격증명 → 401 에러
- [ ] 토큰으로 인증된 사용자 확인
- [ ] 테스트 커버리지 > 85%

### Technical Details
- Framework: FastAPI
- Auth: JWT (HS256)
- DB: 기존 User 테이블

### Estimated Effort
- Effort: 12시간
- Detail:
  - JWT 구현: 3h
  - 엔드포인트: 2h
  - 테스트: 4h
  - 문서: 2h
  - 리뷰/수정: 1h

### Dependencies
- Issue #10 (User 테이블 스키마) - 완료됨

### Labels
- type-feature
- p2-high
- domain-backend
```

### 예시 2: Bug Issue

```markdown
## Bug: 로그인 후 세션이 유지되지 않음

### Type
- [ ] Feature
- [x] Bug
- [ ] Refactoring

### Priority
- [x] P1 (Critical)

### Description
사용자가 로그인하면 JWT 토큰을 받지만,
다음 요청에서 토큰이 인식되지 않음.

### Reproduction Steps
1. POST /api/login (유효한 자격증명)
2. 토큰 받음
3. GET /api/me (Authorization: Bearer [[ORCA_RICH_MD:0b4dd7b54276818c62e5add763cde140:inline-html:%3Ctoken%3E]])
4. 401 Unauthorized 에러

### Expected vs Actual
- Expected: 200 OK + 사용자 정보
- Actual: 401 Unauthorized

### Root Cause (구현 후)
- 토큰 검증 미들웨어가 헤더를 정확히 파싱하지 않음
- "Bearer " 프리픽스를 제거하지 않음

### Solution
- 토큰 파싱 로직 수정
- 테스트 케이스 추가

### Estimated Effort
- Effort: 3시간
- Detail:
  - 원인 분석: 1h
  - 수정: 1h
  - 테스트: 1h

### Labels
- type-bug
- p1-critical
- domain-backend
```

---

## 10. 참고 문서

- [[decision-making-policy.md]] - 의사결정 정책
- [[approval-policy.md]] - 승인 정책
- [[quality-philosophy.md]] - 품질 철학
- [[software-development.md]] - 개발 프로세스

