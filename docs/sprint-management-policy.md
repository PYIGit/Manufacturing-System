# AI Native Sprint 관리 정책 (AI Native Sprint Management Policy)

이 문서는 AI Agent들이 협업하는 AI Native Software Company의 Sprint 운영 방식을 정의합니다.

기존의 Scrum 기반 시간 중심 Sprint는 AI 조직에 적합하지 않습니다. 이 정책은 **목표 중심, 이벤트 기반, 상태 중심**의 새로운 Sprint 관리 방식을 제시합니다.

---

## 1. AI Native Sprint 철학

### 1.1 Sprint의 정의

**Sprint ≠ 시간 단위 (1주, 2주, 1개월)**

**Sprint = 하나의 비즈니스 목표를 달성하기 위한 작업 단위**

```
Sprint는 다음 중 하나입니다:
1. Feature 구현 완료
2. Epic 완성
3. Product Increment 릴리즈
4. 주요 기술 마일스톤 달성

Sprint 기간은 가변적:
- 간단한 기능: 1-2일
- 일반적인 기능: 3-7일
- 복잡한 기능/Epic: 1-3주
- 대규모 프로젝트: 1개월 이상
```

### 1.2 왜 AI Native Sprint는 다른가?

```
기존 Scrum의 문제:
❌ "다음 2주 동안 이것을 해라" (시간 기반)
❌ 매일 Daily Standup (비효율적)
❌ Sprint 종료일에 맞춰 작업 (억지스러움)
❌ 예측 가능성이 높다고 가정 (AI는 예측 불가능)

AI Native의 장점:
✓ "이 Feature를 완성하라" (목표 기반)
✓ 이벤트 기반 협업 (효율적)
✓ 완료 상태 기준 (목표 중심)
✓ 유연한 기간 (현실적)

AI의 특성:
- 사람처럼 매일 8시간 일하지 않음
- 분석, 설계, 구현, 리뷰를 수분~시간 내에 완료
- 예측 가능성이 낮음 (Hallucination, 예상 못한 문제)
- 대신 병렬 작업으로 높은 생산성 달성
- 이벤트 기반 워크플로우에 최적화
```

### 1.3 Sprint 성공 기준

```
✓ 기능성
  - Sprint Goal 달성
  - Acceptance Criteria 100% 만족
  - 예상 품질 기준 충족

✓ 품질
  - DoD 100% 달성
  - 테스트 커버리지 기준 충족
  - Architecture 준수
  - 문서 최신화

✓ 협업
  - 팀 간 의존성 잘 관리
  - Blocker 신속히 해결
  - 병렬 개발 효율성 달성

✓ 지속적 개선
  - Retrospective 수행
  - 개선 항목 다음 Sprint에 반영
  - Knowledge Base 축적
```

---

## 2. Sprint 상태 주기 (State-Driven Lifecycle)

Sprint는 **시간**이 아니라 **상태(State)**로 관리됩니다.

### 2.1 Sprint 상태 정의

```
상태 변화 흐름:

Backlog
  ↓
Sprint Planning
  ↓
Architecture Design (설계)
  ↓
Sprint Package Created (패키지 생성)
  ↓
PM Approval (PM 승인)
  ↓
Development (병렬 개발)
  ├─ Planning Team 작업
  ├─ ML/Backend/Frontend Teams 병렬 작업
  └─ Integration (통합)
  ↓
Code Review (코드 리뷰)
  ↓
QA & Testing (품질 검증)
  ↓
PM Approval for Release (배포 승인)
  ↓
Release & Deployment (릴리즈)
  ↓
Sprint Review (스프린트 검증)
  ↓
Sprint Retrospective (회고)
  ↓
Sprint Close & Archive (종료)
```

### 2.2 각 상태 상세

#### 1️⃣ Backlog (백로그)

```
상태: Sprint에 들어갈 Issue들이 대기 중

담당: PM + Analysis Team
기간: 가변적 (Issue 분석 완료될 때까지)
목적: Sprint 시작 전 준비

필수 조건 (DoR):
- [ ] Issue 설명 명확
- [ ] Acceptance Criteria 정의
- [ ] 기술적 타당성 검증
- [ ] 예상 스코프 산정
- [ ] 의존성 파악

완료 조건:
- Backlog에서 Ready 상태로 전환
- Sprint Planning 리스트 작성
```

#### 2️⃣ Sprint Planning

```
상태: Sprint 목표와 범위를 정의하는 단계

담당: PM + 전체 AI Team
기간: 1-3시간 (복잡도에 따라)
목적: Sprint 목표 합의 및 작업 분해

주요 활동:
1. Sprint Goal 정의
   - 비즈니스 목표 중심으로 작성
   - "API 개발" X → "실시간 예측 API 제공" O
   - 목표에 대한 팀 전원 동의

2. Issue 분해 및 선정
   - Feature → Sub-Issues 자동 분해
   - 각 Issue에 담당 Agent 할당
   - 의존성 파악

3. Architecture 검토
   - 기술적 타당성 검증
   - 리스크 식별
   - Design Review 수행

완료 조건:
- Sprint Goal 최종 확정
- Sprint Backlog 작성
- 모든 Issue가 Ready 상태
- 팀 전원 동의
```

#### 3️⃣ Architecture Design (설계)

```
상태: 기술적 설계 및 계획

담당: Architecture Team / Design Agents
기간: 수 시간 ~ 1-2일
목적: 구현 전 기술 검증

필수 산출물:
- [ ] Architecture Diagram
- [ ] API 명세 (필요시)
- [ ] Database Schema (필요시)
- [ ] 구현 플랜
- [ ] 리스크 및 완화 방법

검증:
- 기존 Architecture와의 일관성
- 성능 요구사항 충족 가능성
- 기술 부채 최소화
- 테스트 전략 수립

완료 조건:
- [ ] 설계 문서 완성
- [ ] PM 검토 및 승인
- [ ] 기술 리스크 제거
```

#### 4️⃣ Sprint Package Created (패키지 생성)

```
상태: 개발을 위한 모든 준비 완료

담당: Sprint Package Manager Agent
기간: 30분 ~ 1시간
목적: 개발 팀이 즉시 시작할 수 있도록 준비

패키지 포함 내용:
- [ ] 모든 Issue (Epic → Features → Sub-Issues)
- [ ] 각 Issue의 설계 문서
- [ ] 의존성 그래프
- [ ] 병렬 개발 플랜
- [ ] 각 Team의 작업 범위
- [ ] Integration 포인트 정의
- [ ] Testing 전략
- [ ] Definition of Done 체크리스트

완료 조건:
- Sprint Package 생성
- 모든 팀이 자신의 작업 범위 인식
- 의존성이 명확히 정의됨
```

#### 5️⃣ PM Approval (PM 승인)

```
상태: PM의 최종 승인

담당: Human PM
기간: 1시간 이내
목적: 목표 달성 가능성 최종 검증

검토 항목:
- [ ] Sprint Goal이 비즈니스 목표 달성에 부합하는가?
- [ ] Scope가 현실적인가?
- [ ] 리스크가 수용 가능한가?
- [ ] 품질 기준을 만족할 것인가?

결정:
1. Approved (진행)
   → Development 단계로 진입
2. Rejected (반려)
   → 수정 후 재제출
3. Conditional Approval (조건부 승인)
   → 특정 조건 충족 시 진행

완료 조건:
- PM 최종 승인
- Sprint 공식 시작
```

#### 6️⃣ Development (개발)

```
상태: 실제 개발 진행

담당: AI Development Teams (병렬)
  - Planning Team (설계/분석 추가)
  - ML Team (ML 모델)
  - Backend Team (API/Database)
  - Frontend Team (UI)
  - Platform Team (DevOps/Infrastructure)

기간: 가변적 (1일 ~ 3주)
목적: 코드 구현 및 통합

병렬 개발 구조:
```

```
Sprint Package
    ↓
┌─────────────────────────────────┐
│    Parallel Development         │
├──────────┬──────────┬───────────┤
│ Planning │ Backend  │ Frontend  │
│  Team    │  Team    │   Team    │
└──────────┴──────────┴───────────┘
    ↓
Integration
    ↓
Complete
```

개발 중 이벤트:
- **Daily Status Report** (비동기)
  - 각 Agent가 진행 상황 자동 보고
  - 이슈: 진도 업데이트 (%, 남은 시간)
  - Blocker 발견 시 즉시 보고

- **Blocker 발견 → 즉시 해결**
  - AI가 Blocker 감지 시 PR/Issue로 보고
  - PM 또는 다른 Team이 1시간 이내 대응
  - 필요시 우선순위 조정

- **의존성 해결**
  - Issue 간 의존성은 미리 정의됨
  - 의존하는 Issue 완료 시 Signal 발송
  - 자동으로 다음 Issue 시작

완료 조건:
- 모든 Issue 구현 완료
- 각 Team의 산출물 준비
- Integration 완료
```

#### 7️⃣ Code Review (코드 리뷰)

```
상태: 모든 코드 변경사항 검증

담당: Code Review Team / Architecture Team
기간: 수 시간 ~ 1-2일
목적: 코드 품질 기준 충족 검증

검토 항목:
- [ ] Architecture 준수
- [ ] 코드 스타일 일관성
- [ ] 테스트 커버리지 (목표 기준 충족)
- [ ] Performance 기준 충족
- [ ] 보안 취약점 없음
- [ ] 문서 최신화
- [ ] 기술 부채 증가 없음

리뷰 프로세스:
1. PR 생성 → Automated Checks 수행
2. Architecture Team Review
3. 피드백 → Developer 수정
4. Approval → Merge 준비

완료 조건:
- 모든 PR Approved
- 모든 Automated Checks 통과
- Code Review Comments 해결
```

#### 8️⃣ QA & Testing (품질 검증)

```
상태: 기능 및 품질 검증

담당: QA Team / Testing Agents
기간: 수 시간 ~ 1-2일
목적: Sprint Goal 달성 및 품질 기준 충족 검증

테스트 범위:
1. Functional Testing
   - [ ] 모든 Acceptance Criteria 확인
   - [ ] Edge Case 확인
   - [ ] Integration 확인

2. Non-Functional Testing
   - [ ] Performance (응답 시간, 처리량)
   - [ ] Scalability (부하 테스트)
   - [ ] Security (보안 검사)
   - [ ] Compatibility (호환성)

3. Regression Testing
   - [ ] 기존 기능 손상 없음
   - [ ] 예상 Side Effect 없음

테스트 결과:
1. All Passed
   → Release Ready (다음 단계)
2. Some Failed
   → Bug Report → Fix → Re-test (Loop)
3. Critical Issues
   → Sprint Rollback 가능

완료 조건:
- 모든 Acceptance Criteria 통과
- 품질 기준 충족 (테스트 커버리지, 성능 등)
- QA 최종 승인
```

#### 9️⃣ PM Approval for Release (배포 승인)

```
상태: 배포 전 최종 검증

담당: Human PM
기간: 1-2시간
목적: 비즈니스 관점에서 최종 검증 및 배포 승인

검토 항목:
- [ ] Sprint Goal 100% 달성
- [ ] Acceptance Criteria 100% 충족
- [ ] 품질 기준 충족
- [ ] 문서 완성
- [ ] 배포 리스크 수용 가능
- [ ] 고객에게 설명 가능한가?

결정:
1. Approved for Release
   → Deployment 진행
2. Rejected
   → 수정 필요 (Rework 단계)
3. Conditional Release
   → 특정 조건 하에 진행

완료 조건:
- PM 최종 승인
```

#### 🔟 Release & Deployment (릴리즈)

```
상태: 프로덕션 배포

담당: DevOps Team / Deployment Agents
기간: 30분 ~ 2시간
목적: 코드를 프로덕션 환경에 배포

배포 프로세스:
1. Pre-deployment Check
   - [ ] 모든 테스트 통과
   - [ ] 문서 최신화
   - [ ] Rollback Plan 준비

2. Deployment
   - [ ] 자동화된 배포 스크립트 실행
   - [ ] 배포 모니터링
   - [ ] 배포 후 Smoke Test

3. Post-deployment
   - [ ] 프로덕션 모니터링
   - [ ] 실시간 로그 확인
   - [ ] 사용자 피드백 수집

완료 조건:
- 프로덕션 배포 완료
- Smoke Test 통과
- 모니터링 정상
```

#### 1️⃣1️⃣ Sprint Review (스프린트 검증)

```
상태: Sprint 결과 검증 및 승인

담당: 전체 Team + PM
기간: 1-2시간
목적: Sprint 목표 달성 최종 검증

검토 항목:

1. Sprint Goal Achieved?
   - [ ] 정의된 Goal 100% 달성
   - [ ] 비즈니스 가치 제공 확인

2. Acceptance Criteria
   - [ ] 모든 Criteria 충족 확인
   - [ ] 데이터로 검증 (테스트 결과, 메트릭)

3. Quality Standards
   - [ ] DoD 100% 달성
   - [ ] 테스트 커버리지 기준 충족
   - [ ] Architecture 준수
   - [ ] 문서 최신화

4. Deliverables
   - [ ] 코드 배포됨
   - [ ] 문서 최신화됨
   - [ ] 필요한 가이드 작성됨

5. Metrics & Insights
   - [ ] Velocity 계산
   - [ ] 완료율
   - [ ] 품질 메트릭
   - [ ] 배포 후 버그 수

결과:
- ✅ Sprint 완전 성공 → Archive
- ⚠️ 부분 완료 → 미완료 항목 다음 Sprint로 이동
- ❌ 실패 → Retrospective에서 원인 분석

완료 조건:
- [ ] Sprint Goal 달성 검증
- [ ] 모든 Quality Criteria 충족
- [ ] PM 최종 승인
```

#### 1️⃣2️⃣ Sprint Retrospective (회고)

```
상태: Sprint 진행 과정 분석 및 개선

담당: 전체 AI Team + PM (자동 수행)
기간: 2-3시간
목적: 지속적 개선을 위한 학습 및 반영

회고 내용:

1. What Went Well (잘된 점)
   - 효율적으로 진행된 부분
   - 팀 협업이 잘된 부분
   - 사용한 프로세스/도구가 효과적이었던 부분
   
   예:
   - "Planning Team의 설계가 정확해서 구현이 빨랐다"
   - "병렬 개발으로 일정을 단축했다"
   - "자동화된 테스트 덕분에 품질 검증이 빨랐다"

2. What Went Wrong (문제가 있었던 점)
   - 예상보다 오래 걸린 부분
   - 의사소통 부족
   - 기술적 문제
   
   예:
   - "Architecture 설계에 3일이 소요되어 예상 초과"
   - "의존성 이슈로 Backend Team 차단됨"
   - "Integration 테스트에서 예상 못한 버그 발견"

3. Root Cause Analysis (근본 원인 분석)
   각 문제에 대해 "Why 5번" 기법 적용
   
   예:
   - Q1: "왜 Architecture 설계가 오래 걸렸나?"
   - A1: "요구사항이 명확하지 않았음"
   - Q2: "왜 요구사항이 명확하지 않았나?"
   - A2: "PM과의 사전 회의가 부족했음"
   - Q3: "왜 사전 회의가 부족했나?"
   - A3: "Sprint Planning 전 충분한 준비 시간이 없었음"
   - Q4: "왜 준비 시간이 없었나?"
   - A4: "이전 Sprint 마무리가 늦었음"
   - Q5: "왜 마무리가 늦었나?"
   - A5: "Integration 이슈가 예상보다 오래 걸렸음"

4. Action Items (개선 항목)
   구체적이고 실행 가능한 개선안
   
   우선순위별 분류:
   - Immediate (다음 Sprint부터 적용)
   - Near-term (1개월 내)
   - Long-term (분기 내)
   
   예:
   - [Immediate] Sprint Planning 전 Architecture Kick-off 미팅 추가
   - [Near-term] Integration 테스트 자동화 강화
   - [Long-term] AI 모델 성능 최적화

5. Knowledge Base Update (지식 베이스 업데이트)
   Sprint 중 발견된 패턴, 문제, 솔루션 기록
   
   기록 내용:
   - 발견한 기술적 인사이트
   - 효과적이었던 패턴
   - 해결한 문제와 솔루션
   - 피해야 할 안티패턴
   
   예:
   - "FastAPI에서 대량 데이터 처리 시 Stream 방식이 효율적"
   - "Unit Test 작성 시 Mock 객체 설계가 중요"
   - "CI/CD 파이프라인에서 Artifact 캐싱으로 40% 속도 향상"

6. Process Improvement (프로세스 개선)
   다음 항목들이 업데이트 필요한지 검토:
   
   - [ ] Prompt (AI Agent의 Instruction)
   - [ ] Workflow (작업 흐름 자동화)
   - [ ] Rule (규칙 및 정책)
   - [ ] Template (이슈 템플릿, 문서 템플릿)
   - [ ] Documentation (가이드, 핸드북)
   - [ ] Engineering Process (개발 프로세스)
   
   예:
   - Prompt 개선: "Architecture Design 생성 AI의 지시사항 개선"
   - Workflow 개선: "Integration 테스트 자동화 추가"
   - Rule 개선: "Blocker 보고 규칙 명확화"
   - Template 개선: "Bug Report 템플릿에 재현 단계 추가"

산출물:
- Sprint Retrospective Report
- Action Items 목록 (우선순위별)
- Knowledge Base 업데이트 사항
- 다음 Sprint에 반영할 개선안

완료 조건:
- Retrospective 보고서 작성
- Action Items 정의 및 우선순위 지정
- Knowledge Base 업데이트
- 다음 Sprint Planning에 개선안 반영 계획 수립
```

#### 1️⃣3️⃣ Sprint Close & Archive (종료)

```
상태: Sprint 공식 종료 및 기록

담당: Sprint Manager Agent + PM
기간: 1-2시간
목적: Sprint 결과 정리 및 차기 Sprint 준비

종료 체크리스트:
- [ ] 모든 이슈 Closed
- [ ] Sprint 메트릭 최종화
- [ ] 문서 정리 및 Archive
- [ ] Knowledge Base 최종 업데이트
- [ ] 차기 Sprint Backlog 작성

Archive 내용:
- Sprint Goals 및 Results
- All Issues (Code changes, PRs, Reviews)
- Test Results & Coverage
- Performance Metrics
- Retrospective Report
- Action Items Status

다음 단계:
- [ ] 차기 Sprint Planning 스케줄
- [ ] Backlog 정리
- [ ] Stakeholder 리포팅 (필요시)

완료 조건:
- Sprint Archive 생성
- 차기 Sprint Backlog 준비 완료
```

---

## 3. Event-Driven 협업 방식

Sprint는 정해진 일정이 아니라 **이벤트**에 의해 진행됩니다.

### 3.1 주요 이벤트

```
1. Issue Created
   → Backlog 상태로 시작
   → 분석 팀이 DoR 검증

2. Issue Ready
   → Sprint Planning에 들어갈 준비 완료
   → PM이 Sprint에 포함 여부 결정

3. Sprint Goal Defined
   → Sprint Planning 완료
   → Architecture Design 단계 시작

4. Architecture Approved
   → 설계 완료 및 PM 승인
   → Development 시작

5. Feature Developed
   → 구현 완료
   → Code Review 시작

6. Code Review Approved
   → 코드 품질 검증 완료
   → QA 시작

7. QA Passed
   → 기능 검증 완료
   → Deployment 준비

8. Deployed to Production
   → 프로덕션 배포 완료
   → 모니터링 시작

9. Sprint Goal Achieved
   → 모든 Acceptance Criteria 달성
   → Sprint Review 수행

10. Sprint Reviewed
    → 최종 검증 완료
    → Retrospective 수행

11. Retrospective Completed
    → 회고 완료
    → Sprint 공식 종료
```

### 3.2 AI Agent의 보고 및 요청

#### When AI Reports Progress (진행 상황 보고)

```
AI가 자동으로 진행 상황을 보고하는 시점:

1. Daily Status Update (매일 또는 작업 완료 시)
   - Issue 진도 업데이트 (%, 남은 시간)
   - 새로 발견한 문제
   - 의존성 상태
   - 예상 완료 시간
   
   형식: GitHub Issue comment
   예: "#401: JWT 구현 90% 완료, 테스트 작성 남음 (예상 1시간)"

2. Blocker Found (차단 요소 발견)
   - 즉시 보고
   - 문제 설명
   - 영향 범위
   - 필요한 지원
   
   형식: Issue + PM 태그
   예: "#403: 외부 API 문서 필요. Backend Team 차단 중."

3. Milestone Completed (단계 완료)
   - Issue를 다음 상태로 전환
   - 다음 단계 담당자에게 Signal
   
   형식: Issue status 변경
   예: "#401 → Review 상태"

4. Risk Identified (리스크 발견)
   - 예상 일정 초과 가능성
   - 기술적 문제
   - 품질 문제
   
   형식: Issue label + comment
   예: "risk" label 추가, "테스트 커버리지 목표 달성 어려움"
```

#### When AI Requests Help (지원 요청)

```
AI가 PM이나 다른 Agent에게 지원을 요청하는 시점:

1. PM Decision Needed (PM 의사결정 필요)
   - Architecture 검토 요청
   - Scope 변경 필요 (원래 계획과 다름)
   - 우선순위 조정 필요
   
   형식: Issue + PM mention
   @PM "Architecture Design이 완료되었습니다. 검토 및 승인 요청합니다."

2. Blocking Dependency (의존성 차단)
   - 다른 Team의 작업 완료 대기 중
   - 외부 정보/리소스 필요
   
   형식: Issue + mention relevant team
   @BackendTeam "#402 API 스펙 확인 필요합니다."

3. Technical Review (기술 리뷰 필요)
   - Architecture Team의 검토
   - Performance Optimization 필요
   
   형식: Issue + mention arch team
   @ArchTeam "성능 최적화 방안 검토 요청"

4. Knowledge Required (지식 필요)
   - 새로운 기술/패턴 적용 필요
   - Knowledge Base에 없는 내용
   
   형식: Issue + documentation tag
   "FastAPI에서 Streaming response 패턴 가이드 필요"
```

#### When to Escalate to PM (PM 에스컬레이션)

```
AI가 PM에게 에스컬레이션하는 상황:

1. Scope Creep 감지
   - 예상 범위를 벗어남
   - 새로운 요구사항 발견
   
   예: "데이터 검증 로직이 예상보다 복잡 (+8시간)"
   → PM: "원래 요구사항? 아니면 추가 범위?"

2. Quality Risk
   - 품질 기준을 만족하기 어려움
   - 테스트 커버리지 달성 불가능
   
   예: "Integration 테스트가 극도로 느림 (각 테스트 5분)"
   → PM: "일정 연장? 테스트 최적화?"

3. Timeline Risk
   - 일정 초과 가능성 높음
   - 예상 시간 크게 증가
   
   예: "Architecture Design 이후 예상 시간 20시간 → 32시간"
   → PM: "일정 조정? Scope 축소?"

4. Critical Issue
   - 프로덕션 환경에서 Critical 버그
   - 보안 취약점 발견
   
   예: "배포 후 인증 토큰 만료 문제 발견"
   → PM: "즉시 수정? 롤백?"

PM 응답 목표: 1시간 이내
```

---

## 4. Sprint Goal 작성 원칙

Sprint Goal은 비즈니스 목표 중심으로 작성되어야 합니다.

### 4.1 Goal 형식

```
Format:
"[사용자/시스템]이 [기능/결과]를 [이용 목적/기대 효과]하도록 한다"

또는

"[비즈니스 가치]를 [제공 방식]으로 제공한다"
```

### 4.2 Good Goal Examples

```
✅ "사용자가 모바일 앱에서 실시간 예측 결과를 확인할 수 있도록 한다"
✅ "ML 모델의 추론 속도를 50%로 개선하여 API 응답 시간을 2초 이내로 한다"
✅ "관리자가 대시보드에서 시스템 상태를 실시간 모니터링할 수 있게 한다"
✅ "테스트 커버리지를 85%로 향상시켜 버그를 40% 감소시킨다"
✅ "JWT 기반 인증 시스템을 도입하여 API 보안을 강화한다"

특징:
- 비즈니스 가치가 명확
- 완료/미완료를 명확히 판단 가능
- 사용자 관점 또는 시스템 관점에서 작성
- 측정 가능한 지표 포함 (선택)
```

### 4.3 Bad Goal Examples

```
❌ "API 개발"
   → 너무 모호. 어떤 API? 왜?

❌ "백엔드 리팩토링"
   → 기술 중심. 비즈니스 가치 불명확

❌ "#401, #402, #403 이슈 완료"
   → Issue 나열. 목표가 아님

❌ "성능 최적화"
   → 구체적이지 않음. 어떤 성능? 어느 정도?

❌ "좋은 코드 작성"
   → 측정 불가능. "좋은" 기준이 모호
```

### 4.4 Sprint Goal 정의 프로세스

```
1. PM이 후보 Goal 제시 (비즈니스 관점)
   "고객이 API를 통해 실시간 예측 결과를 받을 수 있게 하고 싶다"

2. Architecture Team이 가능성 검토
   "기술적으로 가능하고, 이 기능들이 필요합니다: [API, DB, Frontend]"

3. 전체 Team이 Goal 검증
   - [ ] Goal이 명확한가?
   - [ ] 완료 기준이 명확한가?
   - [ ] 비즈니스 가치가 있는가?
   - [ ] 실현 가능한가? (risk 수용 가능)

4. Goal 최종화
   "사용자가 모바일 앱에서 실시간 예측 결과를 확인할 수 있게 한다"

5. Acceptance Criteria 정의
   - [ ] API가 100ms 이내 응답
   - [ ] 예측 정확도 95% 이상
   - [ ] 모바일 UI 구현
   - [ ] 엣지 케이스 처리
   - [ ] 문서 완성

6. Team 전원 동의
   "이 Goal을 이번 Sprint에 달성하겠습니다"
```

---

## 5. Sprint와 Issue의 관계

### 5.1 구조

```
Sprint (비즈니스 목표)
  ├─ Feature Issue 1 (사용자 로그인)
  │  ├─ Sub-Issue 1.1 (JWT 토큰 생성)
  │  ├─ Sub-Issue 1.2 (로그인 API)
  │  ├─ Sub-Issue 1.3 (인증 미들웨어)
  │  └─ Sub-Issue 1.4 (테스트)
  │
  ├─ Feature Issue 2 (대시보드)
  │  ├─ Sub-Issue 2.1 (Backend API)
  │  ├─ Sub-Issue 2.2 (Frontend UI)
  │  └─ Sub-Issue 2.3 (테스트)
  │
  └─ Technical Issue (성능 최적화)
     ├─ Sub-Issue 3.1 (DB 쿼리 최적화)
     └─ Sub-Issue 3.2 (캐싱 추가)
```

### 5.2 Issue 분해 원칙

```
1. Planning Team의 역할
   - Feature Issue를 분석
   - 기술 관점에서 Sub-Issue 분해
   - 각 Sub-Issue에 필요한 작업 정의
   - 의존성 파악

2. 분해 기준
   - 각 Sub-Issue는 1-2명이 1-2일 내에 완료 가능
   - 명확한 Acceptance Criteria 정의
   - 의존성이 최소화되도록 분해
   - 병렬 처리 최대화

3. 예시: 사용자 로그인 Feature 분해

   Feature: 사용자가 JWT 기반 로그인 가능
   
   분해:
   - JWT 토큰 생성 (수학 + 암호화, Backend Agent)
   - 로그인 API 엔드포인트 (Backend Agent)
   - 인증 미들웨어 (Backend Agent)
   - 로그아웃 API (Backend Agent)
   - 로그인 테스트 (QA)
   - 문서 작성 (Documentation)
   
   의존성:
   - JWT 생성 → 로그인 API (의존)
   - JWT 생성 → 인증 미들웨어 (의존)
   - 로그인/로그아웃 → 테스트 (의존)
   
   병렬 작업:
   - JWT 생성 (1일)
   - 동시에 로그인 API + 미들웨어 설계 (0.5일)
   - JWT 완료 후 API + 미들웨어 구현 (1.5일)
   - 동시에 테스트 + 문서 작성 (1일)
   
   총 일정: ~3일
```

### 5.3 의존성 관리

```
Issue 간 의존성 유형:

1. Blocking Dependency (차단)
   - A 완료 → B 시작 가능
   - 예: JWT 생성 → 로그인 API
   - 대응: A 우선 처리, B는 다른 작업 진행

2. Information Dependency (정보 필요)
   - B가 A의 결과 정보 필요 (A 미완료도 진행 가능)
   - 예: Backend API 설계 → Frontend 개발
   - 대응: 설계 문서 먼저 공유, Frontend는 Mock API 사용

3. Integration Dependency (통합 필요)
   - A와 B가 각각 진행되지만 마지막에 통합 필요
   - 예: Backend 개발 + Frontend 개발
   - 대응: Integration 단계 별도 계획

의존성 추적:
- 각 Issue에 "Depends on" label
- 의존하는 Issue를 명시
- 자동으로 우선순위 계산
```

---

## 6. 병렬 개발 (Parallel Development)

병렬 개발은 AI Native Sprint의 핵심입니다.

### 6.1 병렬 개발 구조

```
Sprint Goal: "사용자가 예측 결과를 확인할 수 있게 한다"

┌─────────────────────────────────────────────────┐
│         Sprint Package                          │
├─────────────────────────────────────────────────┤
│ • ML Model Development                          │
│ • Backend API Implementation                    │
│ • Frontend UI Implementation                    │
│ • Database Schema Design                        │
│ • Testing Strategy                              │
└─────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────┐
│   Parallel Development                          │
├─────────────┬──────────────┬────────────────────┤
│ ML Team     │ Backend Team │ Frontend Team      │
├─────────────┼──────────────┼────────────────────┤
│ • Model     │ • API        │ • UI Component     │
│   training  │   endpoint   │ • State Mgmt       │
│ • Inference │ • Database   │ • Integration      │
│   testing   │   migration  │   with API         │
│ • Benchmark │ • Testing    │                    │
│             │ • Docs       │                    │
└─────────────┴──────────────┴────────────────────┘
         ↓
┌─────────────────────────────────────────────────┐
│   Integration Testing                           │
├─────────────────────────────────────────────────┤
│ • API ↔ Frontend 통신 확인                      │
│ • End-to-End 테스트                             │
│ • Performance 검증                              │
│ • Smoke Test                                    │
└─────────────────────────────────────────────────┘
         ↓
┌─────────────────────────────────────────────────┐
│   Quality Assurance                             │
├─────────────────────────────────────────────────┤
│ • Functional Testing                            │
│ • Edge Case Testing                             │
│ • Regression Testing                            │
│ • Security Testing                              │
└─────────────────────────────────────────────────┘
```

### 6.2 병렬 개발 협업 원칙

#### 1. Interface First 설계

```
병렬 개발의 핵심: 팀 간 Interface 먼저 정의

프로세스:
1. 모든 팀이 모여 Interface 논의
   - Backend: "API 엔드포인트는 이렇습니다"
   - Frontend: "이 데이터 형식으로 주세요"
   - ML: "이 형식의 입력 받겠습니다"

2. Interface 확정
   - API 스펙 문서
   - Data Format 정의
   - Error 처리 방식

3. Mock Implementation 생성
   - Frontend: Mock Backend API
   - Backend: Mock ML 모델
   - Integration: Mock DB

4. 병렬 개발 시작
   - 각 팀이 독립적으로 개발
   - Mock을 이용해 통합 테스트

5. 실제 구현 통합
   - Mock 제거
   - 실제 구현 연결
   - Integration 테스트

예시:
```
```
API Spec (사전 정의)
─────────────────
Endpoint: POST /api/predict
Request:
  {
    "input": [1.0, 2.0, 3.0],
    "model": "v1"
  }
Response (Success):
  {
    "result": 0.95,
    "confidence": 0.99,
    "timestamp": "2025-01-15T10:30:00Z"
  }
Response (Error):
  {
    "error": "Invalid input",
    "code": "INVALID_INPUT"
  }

Backend 팀:
✓ API 엔드포인트 생성
✓ Request validation
✓ Response serialization
✓ Error handling
✓ Mock ML 모델로 테스트

Frontend 팀:
✓ UI 컴포넌트 생성
✓ API 호출 로직
✓ 응답 처리
✓ Error display
✓ Mock Backend로 테스트

ML 팀:
✓ 실제 모델 학습
✓ 추론 로직 구현
✓ 성능 벤치마크
✓ 예시 입출력 테스트

통합:
✓ Mock 제거
✓ 실제 API 연결
✓ End-to-End 테스트
✓ Performance 검증
```

#### 2. 의존성 관리

```
의존성을 명확히 하고 병렬 작업을 최대화:

Good (병렬 가능):
Backend: JSON API 구현
Frontend: Mock API로 UI 구현
→ 의존성: JSON 스펙만 정의 (병렬 진행)

Bad (순차적):
Backend: API 구현 → Frontend: 배포될 때까지 대기
→ 비효율적

전략:
1. Interface 먼저 정의 (모든 팀)
2. Mock Implementation 생성 (각 팀)
3. 병렬로 구현 (최대 1주)
4. Mock 제거 및 통합 (며칠)
```

#### 3. 실시간 협업

```
팀 간 의사소통:

동기식 (Blocking):
❌ 매일 회의 X
✓ 중요한 의사결정 시에만 회의

비동기식 (Non-blocking):
✓ GitHub Issues에 질문/답변
✓ PR에 코멘트
✓ Slack 메시지

Blocker 발생 시:
1. 즉시 Issue에 보고
2. 관련 팀에 멘션
3. 1시간 내 응답 목표
4. 필요시 5분 회의

예:
Frontend Agent가 Backend API 스펙 변경 필요
→ GitHub Issue comment 작성
@BackendTeam "응답 형식에 'timestamp' 추가 필요합니다"
→ Backend Team이 1시간 내 스펙 업데이트
→ Frontend가 Mock 업데이트하고 계속 개발
```

#### 4. 병렬 개발 체크리스트

```
Sprint Planning:
- [ ] 각 Team의 작업 범위 명확
- [ ] 팀 간 Interface 정의
- [ ] Mock Implementation 계획
- [ ] 의존성 그래프 작성
- [ ] Integration 포인트 정의

Development:
- [ ] 각 팀이 Mock으로 독립 개발
- [ ] Daily Status 비동기 보고
- [ ] Blocker 발견 시 즉시 보고
- [ ] PR 리뷰 병렬 진행
- [ ] 테스트 작성 병렬 진행

Integration:
- [ ] Mock 제거
- [ ] 실제 구현 연결
- [ ] End-to-End 테스트
- [ ] Performance 검증
- [ ] Regression 확인
```

---

## 7. Sprint 메트릭 및 추적

### 7.1 추적 메트릭

#### Per-Sprint 메트릭

```
Velocity (생산성)
- 완료한 Issue 수 또는 Story Point
- 비교: 예상 vs 실제
- 추세: Sprint 간 비교

Completion Rate (완료율)
- 계획 대비 완료 이슈 수 (%)
- 목표: > 95%
- 지표: 계획 이슈 / 완료 이슈

Lead Time (리드 타임)
- Issue 생성 → 배포 (일)
- 목표: < 7일
- 지표: 프로세스 효율성

Cycle Time (사이클 타임)
- Backlog → Complete (일)
- 목표: < 3일
- 지표: 개발 속도

Quality Metrics
- Test Coverage (%)
- Bug Escape Rate (배포 후 발견 버그)
- Code Quality Score
- Performance (응답 시간, 처리량)

Team Metrics
- Retrospective 참여율
- Action Item 이행율
- 팀 만족도 (1-10)
```

#### Trend 분석 (분기별/반기별)

```
Velocity Trend
- 생산성이 증가하는가?
- 팀이 더 효율적으로 일하는가?

Quality Trend
- 버그가 감소하는가?
- 테스트 커버리지가 향상되는가?

Process Improvement
- Cycle Time이 단축되는가?
- 의존성 이슈가 감소하는가?

Team Growth
- 새로운 기술 습득?
- Knowledge Base 성장?
```

### 7.2 메트릭 해석

```
Velocity가 떨어졌다?
→ 원인: 복잡한 기능? 새 기술? 팀원 변화?
→ 대응: 난이도 조정? 학습 시간? 지원?

완료율이 낮다?
→ 원인: 계획 부정확? 의존성? 리스크?
→ 대응: Planning 강화? Issue 분해 개선? 리스크 완화?

배포 후 버그 많다?
→ 원인: 테스트 부족? QA 약함? 설계 오류?
→ 대응: 테스트 자동화? 리뷰 강화? 설계 검증?

팀 만족도 낮다?
→ 원인: 과중한 작업? 커뮤니케이션 부족? 기술 어려움?
→ 대응: Workload 조정? 소통 개선? 학습 지원?
```

---

## 8. AI Agent의 자동 역할

### 8.1 Sprint Manager Agent

```
역할: Sprint 전체 오케스트레이션

책임:
- Sprint Backlog 관리
- Issue 상태 추적
- 의존성 그래프 유지
- Daily Status 수집 및 요약
- Burndown Chart 자동 생성
- Blocker 감지 및 보고

실행 주기:
- 매시간 또는 이벤트 기반
- Issue 변화 감지 시 자동 업데이트
- 일일 스냅샷 생성
```

### 8.2 Architecture Design Agent

```
역할: 기술 설계 및 검증

책임:
- Feature 요구사항 분석
- Architecture Diagram 생성
- API 명세 작성
- Database Schema 설계
- 구현 계획 수립
- 기술 리스크 식별

산출물:
- Architecture Document
- API Spec
- Design Diagram
- Implementation Plan
- Risk Report
```

### 8.3 Code Review Agent

```
역할: 코드 품질 검증

책임:
- PR 자동 리뷰
- Code Style 검사
- Architecture 준수 확인
- Test Coverage 검증
- Performance 체크
- Security 스캔

결과:
- Automated Feedback
- Architecture Violations 식별
- Quality Metrics 수집
- Approval 또는 Change Request
```

### 8.4 QA Testing Agent

```
역할: 기능 및 품질 검증

책임:
- Acceptance Criteria 검증
- Functional Testing 수행
- Edge Case 테스트
- Regression Testing
- Performance Testing
- 버그 리포트

산출물:
- Test Report
- Bug List (심각도별)
- Quality Metrics
- Pass/Fail 판정
```

### 8.5 Knowledge Engineer Agent

```
역할: Knowledge Base 관리 및 축적

책임:
- Sprint 중 발견사항 기록
- 패턴 및 솔루션 정리
- 문서화
- 다음 Sprint에 반영할 교훈 정리

산출물:
- Engineering Playbook 업데이트
- Lessons Learned 문서
- Reusable Templates/Prompts
- Best Practices 가이드
```

---

## 9. Sprint와 Continuous Improvement

### 9.1 각 Sprint 종료 시 개선

#### 1. Retrospective 진행

```
Sprint 종료 → Retrospective 수행

내용:
1. What Went Well (keep)
2. What Went Wrong (improve)
3. Root Cause Analysis
4. Action Items (실행 가능한 개선안)
5. Knowledge Base Update
```

#### 2. Process Improvement

```
다음 항목들 중 개선이 필요한지 검토:

Prompts
- [ ] AI Agent 지시사항 개선 필요?
- [ ] 명확성 증대?
- 예: "Architecture Design Prompt에 성능 요구사항 명시"

Workflows
- [ ] 작업 흐름 자동화 추가?
- [ ] 단계 통합?
- 예: "Integration 테스트 자동화 추가"

Rules
- [ ] 규칙 명확화 필요?
- [ ] 예외 처리 개선?
- 예: "Blocker 보고 기준 명확화"

Templates
- [ ] Issue 템플릿 개선?
- [ ] 문서 템플릿 개선?
- 예: "Bug Report에 재현 단계 필드 추가"

Documentation
- [ ] 가이드 부족?
- [ ] 최신화 필요?
- 예: "새로운 라이브러리 사용 가이드 작성"

Engineering Process
- [ ] 프로세스 단순화?
- [ ] 중복 제거?
- 예: "Sprint Review와 QA 단계 통합"
```

#### 3. Knowledge Base 업데이트

```
Sprint 중 발견사항을 Knowledge Base에 축적:

예시:

발견:
"FastAPI에서 대량 데이터 처리 시 Stream Response가 
일반 JSON Response보다 50% 빠르다"

→ Knowledge Base에 기록:
// docs/engineering-playbook.md
## Performance: Streaming vs JSON Response
- Context: FastAPI + Large Data (> 100MB)
- Finding: Stream 방식이 50% 더 빠름
- Trade-off: Stream은 partial failure 처리 복잡
- Recommendation: 100MB 이상 데이터는 Stream 사용
- Example: [링크]

발견:
"Unit Test 작성 시 Mock 객체 설계가 테스트 속도에 큰 영향"

→ Knowledge Base에 기록:
// docs/testing-guide.md
## Mock Design Best Practices
- Problem: 지나치게 복잡한 Mock은 테스트 느려짐
- Solution: Mock 객체는 최소한의 기능만 구현
- Example: [Bad Example] vs [Good Example]

발견:
"CI/CD 파이프라인에서 Artifact 캐싱으로 40% 빌드 시간 단축"

→ Knowledge Base에 기록:
// docs/ci-cd-guide.md
## Build Optimization: Artifact Caching
- Setup: [설정 방법]
- Result: 40% 빌드 시간 감소
- Implementation: [코드]
```

### 9.2 분기별 전략 검토 (분기별 회고)

```
매 분기 (3개월) 종료 시:

1. 분기 성과 검토
   - Velocity 추세
   - 완료한 주요 기능
   - 품질 메트릭
   - 팀 성장

2. 전략 조정
   - 목표 달성도
   - 예상과의 차이
   - 다음 분기 우선순위

3. 프로세스 정비
   - 누적된 개선사항 검토
   - 큰 변화 필요 여부
   - Policy 업데이트

4. Knowledge Base 정기 정비
   - 오래된 정보 제거
   - 새로운 패턴 통합
   - 문서 구조 개선
```

---

## 10. Sprint 중 할 수 없는 것

### 10.1 명확한 금지 사항

```
Sprint 중에 할 수 없는 것:

1. Sprint Goal 변경
   ❌ "이 목표는 중요하지 않으니 다른 것으로"
   → Goal은 Sprint Planning에 확정
   → 변경은 새 Sprint에서만 가능

2. Core Architecture 변경
   ❌ "전체 구조를 다시 설계해야 해"
   → Architecture는 Planning에 확정
   → 변경은 다음 Sprint 계획 단계에서

3. 중요한 의존성 추가
   ❌ "새로운 외부 라이브러리 추가합시다"
   → 의존성은 Planning에서 파악
   → 추가는 새 Sprint Planning에서 결정

4. 팀 구성 대폭 변경
   ❌ "Backend Team 해체하고 재구성"
   → Sprint 중 팀 변경 금지
   → 변경은 Sprint 종료 후
```

### 10.2 예외 상황

```
예외가 인정되는 경우:

1. Critical Bug (프로덕션)
   - 즉시 우선순위 최고
   - 다른 이슈 미루기 가능
   - PM 승인 필수
   - Retrospective에서 기록

   예: "배포된 API가 응답하지 않음"
   → 즉시 수정 시작
   → Sprint Goal 일정 조정 가능

2. Security Issue
   - Critical보다 높은 우선순위
   - 즉시 대응
   - 다른 모든 것 멈춤 가능
   
   예: "SQL Injection 취약점 발견"
   → 즉시 패치 및 배포

3. 의존성 발견
   - 예상 못한 의존성 발견
   - 투명하게 공유
   - 일정 조정 가능
   - 근본 원인 분석 (Planning 단계)
   
   예: "예상 못한 Database 성능 문제"
   → 영향도 평가
   → Sprint Goal 조정 또는 일정 연장

4. Customer Request (Critical)
   - 비즈니스 임팩트 크면 검토
   - PM 의사결정 필수
   - Sprint Goal 변경 고려
   
   예: "주요 고객이 긴급 기능 요청"
   → PM이 비용/이득 평가
   → 추가할 경우 다른 이슈 미루기

모든 예외:
- PM 승인 필수
- 추이 기록 (Retrospective에서 분석)
- 근본 원인 분석 (왜 예외 상황 발생?)
- 재발 방지 대책 수립
```

---

## 11. Sprint 체크리스트

### 11.1 Sprint Planning 체크리스트

```
준비 단계 (Planning 전):
- [ ] Issue들이 DoR 만족하는가?
- [ ] 우선순위 확인
- [ ] 기술적 타당성 검증
- [ ] PM이 비즈니스 목표 준비

Planning 진행:
- [ ] Sprint Goal 정의 (비즈니스 중심)
- [ ] Issue 분해 및 선정
- [ ] 각 Issue 담당자 할당
- [ ] 의존성 파악
- [ ] Architecture 검토
- [ ] 리스크 식별
- [ ] Team 전원 동의

완료:
- [ ] Sprint Backlog 최종화
- [ ] 각 팀이 자신의 범위 명확히 이해
- [ ] Mock Implementation 계획
- [ ] PM 최종 승인
```

### 11.2 Development 진행 중 체크리스트

```
매일 또는 이벤트:
- [ ] Daily Status 보고 (Issue comment)
- [ ] 의존성 상태 확인
- [ ] Blocker 발견 시 즉시 보고
- [ ] PR 리뷰 진행
- [ ] 테스트 작성
- [ ] 문서 업데이트

병렬 팀:
- [ ] 각 팀이 Mock으로 독립 개발
- [ ] Interface 변경 시 즉시 알림
- [ ] 팀 간 협력 (Answer questions in 1 hour)
```

### 11.3 Sprint 종료 체크리스트

```
Code Review:
- [ ] 모든 PR 리뷰 완료
- [ ] Architecture 준수 확인
- [ ] Code Style 일관성
- [ ] 테스트 커버리지 기준 충족

QA:
- [ ] 모든 Acceptance Criteria 통과
- [ ] Edge Case 테스트
- [ ] Regression 테스트
- [ ] Performance 기준 충족
- [ ] Security 검사

PM Approval:
- [ ] Sprint Goal 달성 검증
- [ ] 배포 준비 완료
- [ ] PM 최종 승인

Release:
- [ ] 프로덕션 배포
- [ ] Smoke Test 통과
- [ ] 모니터링 정상

Sprint Review:
- [ ] Goal 달성 여부 최종 확인
- [ ] Metrics 정리
- [ ] Stakeholder 리포팅

Retrospective:
- [ ] Keep / Improve / Try 논의
- [ ] Root Cause Analysis
- [ ] Action Items 정의
- [ ] Knowledge Base 업데이트
- [ ] 다음 Sprint에 반영 계획

Sprint Close:
- [ ] 모든 Issue Closed
- [ ] Archive 생성
- [ ] 차기 Sprint Planning 스케줄
```

---

## 12. 참고 문서

[[issue-management-policy.md]] - Issue 관리
[[quality-philosophy.md]] - 품질 정의 및 DoR/DoD
[[decision-making-policy.md]] - PM 의사결정
[[communication-policy.md]] - AI Agent 간 커뮤니케이션
[[engineering-governance.md]] - 엔지니어링 운영
[[human-ai-collaboration.md]] - Human PM과 AI의 협업 방식
[[risk-management.md]] - 위험 관리
