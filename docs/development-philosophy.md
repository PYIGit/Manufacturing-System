# 개발 철학 (Development Philosophy)

이 문서는 [[engineering-principles.md]]의 각 원칙을 우리 조직에서 어떻게 구체적으로 실행하는지를 설명합니다.

---

## 1. 우리의 개발 과정

### 단계별 프로세스

```
[요구사항 정의]
    ↓
[아키텍처 설계] → (문서, 다이어그램)
    ↓
[구현 계획] → (작업 분해, 의존성 파악)
    ↓
[구현] → (코드 작성, 테스트 동시 작성)
    ↓
[리뷰] → (설계/구현 리뷰)
    ↓
[테스트] → (자동화 테스트 + 수동 검증)
    ↓
[배포] → (자동화된 배포)
    ↓
[모니터링] → (실시간 상태 감시)
```

### 각 단계의 특징

#### Phase 1: 요구사항 정의 (Requirements Definition)

- **담당**: PM(주도) + AI(분석/제안)
- **산출물**: Requirements Specification Document
- **기준**: 다음 기준을 모두 충족해야 "정의 완료"
  - Functional Requirements: 명확하고 검증 가능한가?
  - Non-functional Requirements: 성능, 확장성, 신뢰성 수치 명시?
  - Constraints: 예산, 일정, 기술 제약 명시?
  - Acceptance Criteria: 각 요구사항마다 검증 기준 정의?

#### Phase 2: 아키텍처 설계 (Architecture Design)

- **담당**: AI(주도) + PM(검토/승인)
- **산출물**: 
  - Architecture Document (Context diagram, Container diagram, Component diagram)
  - Technology Stack Selection 근거
  - Data Flow Diagram
  - Integration Points 정의
- **검증**: 
  - 모든 요구사항을 어떻게 충족하는가?
  - 성능/확장성/신뢰성 달성 가능한가?
  - 기술적 위험 요소는?

#### Phase 3: 구현 계획 (Implementation Plan)

- **담당**: AI(주도)
- **산출물**: 
  - Work Breakdown Structure (WBS)
  - Task 리스트 with 예상 소요 시간
  - 의존성 정의 (critical path 파악)
  - Risk 식별 및 대응 계획
- **기준**: 각 Task가 "작업 정의서" 수준으로 명확한가?

#### Phase 4: 구현 (Implementation)

- **담당**: AI(주도)
- **특징**:
  - Test-Driven: 먼저 테스트 작성, 그 다음 구현
  - Incremental: 작은 단위로 구현하고 자주 통합
  - Documentation Inline: 코드와 함께 설명 추가
- **품질 기준**:
  - Code coverage &gt; 80% (새 코드 기준)
  - Cyclomatic complexity &lt; 10 per function
  - All automated tests passing
  - Lint/Format 통과

#### Phase 5: 리뷰 (Review)

- **담당**: AI(검토 받는 쪽) + PM(리뷰)
- **종류**: 
  - Code Review: 구현이 설계를 따르는가? 품질은?
  - Design Review: 변경 사항이 있는가? 추가 학습점?
  - Test Review: 테스트가 충분한가? 엣지 케이스는?
- **기준**: "이 코드를 5년 후에도 수정할 수 있는가?"

#### Phase 6: 테스트 (Testing)

- **담당**: AI(수행) + PM(검증)
- **종류**:
  - Automated Testing: Unit, Integration, E2E (CI/CD에서 자동 실행)
  - Manual Testing: 주요 사용자 시나리오 검증
  - Performance Testing: 성능 기준 충족?
  - Security Testing: 보안 문제 없는가?
- **기준**: 정의된 모든 기능이 정의된 기준을 충족?

#### Phase 7: 배포 (Deployment)

- **담당**: AI(주도) + PM(승인)
- **프로세스**:
  - Blue-Green Deployment: 무중단 배포
  - Rollback Plan: 문제 발생 시 이전 버전으로 복구
  - Smoke Test: 배포 후 기본 기능 작동 확인
- **기준**: 0 downtime, 자동화 배포

#### Phase 8: 모니터링 (Monitoring)

- **담당**: AI(감시) + PM(임계값 관리)
- **감시 항목**:
  - 가용성: 시스템이 응답하는가? (99.9% SLA)
  - 성능: 응답 시간이 임계값 이내인가? (p99 &lt; 1s)
  - 정확성: 예측/의사결정이 맞는가? (정확도 &gt; 95%)
  - 안정성: 에러가 없는가? (에러율 &lt; 0.1%)
- **알림**: 임계값 넘으면 자동 알림 + 자동 대응 (가능한 경우)

---

## 2. AI-Human 협업 방식

### 역할 분담 원칙


| 활동      | Human PM | AI Agent | 협업 여부 |
| ------- | -------- | -------- | ----- |
| 전략 수립   | ●●●      | ●        | 높음    |
| 요구사항 정의 | ●●●      | ●        | 높음    |
| 아키텍처 설계 | ●        | ●●●      | 높음    |
| 구현 계획   | ●        | ●●●      | 중간    |
| 코드 구현   | -        | ●●●      | 낮음    |
| 단위 테스트  | -        | ●●●      | 낮음    |
| 코드 리뷰   | ●●●      | ●        | 높음    |
| 통합 테스트  | ●        | ●●       | 중간    |
| 배포 승인   | ●●●      | -        | 낮음    |
| 장애 대응   | ●●       | ●●       | 높음    |


**범례**: ●●● = 주도, ●● = 참여, ● = 조력, - = 관여 없음

### 의사결정 방식

#### 1. AI의 자율적 결정 (Autonomous)

**범위**: Minor 결정, 정해진 가이드라인 존재, 사후 보고

**예**:

- 변수명 변경 (e.g., `x` → `user_id`)
- 함수 내부 구현 방식 선택 (if vs switch)
- 라이브러리 버전 업그레이드 (패치 레벨)
- 문서 작성 방식 선택
- 테스트 작성 방식 선택

**프로세스**:

```
AI: 작업 수행
  ↓
AI: Commit에 결정 근거 기록
  ↓
PM: 정기 리뷰 시 확인 (주 1회)
```

**검증**: Commit 메시지에 "결정 및 근거" 명시 필수

#### 2. AI의 제안, PM의 리뷰 (Proposed)

**범위**: Medium 결정, 영향 범위가 중간, 다른 컴포넌트에 영향

**예**:

- 새로운 라이브러리 추가
- 데이터 구조 변경 (기존 코드에 영향)
- API 변경 (클라이언트에 영향)
- 성능 최적화로 인한 복잡도 증가
- 큰 규모의 리팩토링

**프로세스**:

```
AI: 제안 문서 작성 (이유, 영향, 대안 포함)
  ↓
AI: "Design Proposal" 이슈 생성
  ↓
PM: 리뷰 및 결정
  ↓
AI: 승인 후 구현 (또는 재검토)
```

**검증**: 제안 문서에 다음 포함 필수:

- What: 무엇을 변경하는가?
- Why: 왜 필요한가?
- Impact: 어떤 영향을 미치는가?
- Alternatives: 다른 선택지는? 왜 이것을 선택?
- Cost: 개발 비용, 유지보수 비용?

#### 3. PM의 의사결정 (PM-Led)

**범위**: Major 결정, 프로젝트 방향, 기술 선택

**예**:

- 기술 스택 선택 (Python vs Java, FastAPI vs Django)
- 프로젝트 범위 변경
- 일정 또는 리소스 변경
- 주요 아키텍처 변경 승인
- 새로운 종속성 추가
- 보안/규정 준수 결정

**프로세스**:

```
AI: 분석 및 옵션 제시
  ↓
PM: 전략적 판단으로 결정
  ↓
AI: 결정 근거와 함께 다음 단계 계획 수립
```

**검증**: 결정 기록(decision log)에 "결정, 이유, 의사결정자"를 명시

### 커뮤니케이션 패턴

#### 정보 공유

- **일일**: 자동 테스트 결과, 커밋 요약
- **주간**: 진도 리포트, 주요 이슈, 위험 요소
- **월간**: 프로젝트 상태, 메트릭, 개선점

#### 상태 추적

```
Issue Tracking (GitHub):
- 각 작업은 Issue로 관리
- AI가 Issue 생성/업데이트
- PM이 우선순위, 상태, 승인 관리
```

#### 문제 보고

```
심각도별 대응:

Critical (시스템 다운):
- 즉시 알림
- 30분 내 임시 해결책 제시
- 원인 분석 및 영구 해결책 24시간 내

High (주요 기능 오류):
- 4시간 내 분석 완료
- 48시간 내 수정 완료

Medium (부분 기능 오류):
- 스프린트 내 수정
- 패치 릴리스로 배포

Low (작은 이슈):
- 다음 메이저 릴리스에 포함
- 또는 기술 부채로 관리
```

---

## 3. 장기 유지보수성 관점의 개발

### 설계 원칙

#### Single Responsibility Principle (SRP)

각 컴포넌트/함수/클래스는 하나의 책임만 가집니다.

- **효과**: 변경이 영향 범위를 최소화
- **검증**: "이 함수를 한 문장으로 설명할 수 있는가?"

#### Dependency Inversion Principle (DIP)

구체적 구현이 아닌 추상 인터페이스에 의존합니다.

- **효과**: 구현 변경이 다른 부분에 영향 없음
- **예시**: `FileStorage`와 `CloudStorage`는 모두 `IStorage` 인터페이스 구현

#### Open/Closed Principle (OCP)

확장에는 열려있고 수정에는 닫혀있습니다.

- **효과**: 새 기능 추가 시 기존 코드 수정 불필요
- **예시**: 새로운 모델 추가 시 기존 모델 코드 수정 없음

### 코드 가독성

#### 명명 규칙

```
변수/함수: snake_case (user_id, calculate_total_cost)
클래스: PascalCase (UserManager, DataProcessor)
상수: UPPER_SNAKE_CASE (MAX_RETRIES, DEFAULT_TIMEOUT)
Private: 이름 앞에 underscore (_internal_state)
```

#### 함수/메서드 길이

- **목표**: 함수당 평균 라인 수 &lt; 30줄
- **원칙**: "한 화면에 보일 정도"의 길이
- **예외**: Data processing 함수는 40줄까지 허용

#### 복잡도

```
Cyclomatic Complexity:
- 이상적: < 5
- 허용: < 10
- 위험: > 10 (리팩토링 필요)

측정 도구: 자동 린팅 도구에서 체크
```

#### 주석 사용

```
주석이 필요한 경우:
1. Why, not What (코드에서 보이는 것은 주석 불필요)
2. 알고리즘이 비표준인 경우
3. Workaround인 경우 (이슈 번호 포함)
4. 성능 최적화 이유
5. 예상 밖의 동작

주석이 불필요한 경우:
1. 좋은 이름의 함수/변수로 자명한 경우
2. 코드가 읽기 쉬운 경우
```

### 문서화 표준

#### 필수 문서

```
각 모듈마다:
1. README: 목적, 사용법, 예제
2. Architecture: 컴포넌트 구조, 데이터 흐름
3. API: 공개 인터페이스, 입출력, 에러 정의
4. Setup: 개발 환경 설정, 테스트 실행 방법
5. Deployment: 배포 절차, 설정, 마이그레이션
```

#### 문서 최신화 규칙

```
코드 변경 시 문서 업데이트:
- API 변경 → API 문서 즉시 수정
- 아키텍처 변경 → Architecture 문서 5일 내 수정
- 설정 변경 → Setup 문서 즉시 수정

검증: PR 머지 시 문서 변경 여부 확인
```

---

## 4. 개선 문화

### Sprint 기반 개선

#### Sprint Retrospective

- **목표**: "우리는 더 잘할 수 있는가?"
- **항목**: 
  - 잘한 것 (Keep)
  - 개선할 것 (Improve)
  - 시도할 것 (Try)
- **산출**: 다음 sprint에서 실행할 개선 사항 정의

#### 메트릭 추적

```
추적할 메트릭:

개발 속도:
- Velocity (sprint당 완료 task 수)
- Lead time (요구사항 → 배포 소요 시간)
- Cycle time (작업 시작 → 완료 소요 시간)

품질:
- Code coverage (전체, 신규 코드)
- Bug density (배포 후 버그/1000줄)
- Test passing rate

효율성:
- Rework rate (반려된 PR %)
- 리뷰 소요 시간
- 배포 빈도

안정성:
- 가용성 (%)
- MTTR (장애 해결 시간)
- MTTD (장애 감지 시간)
```

### 학습 문화

#### 기술 세션 (월 1회)

- AI Agent들이 배운 기술/패턴 공유
- PM이 새로운 기술 요청/제안
- 다른 팀 경험 공유

#### 코드 리뷰 문화

- 리뷰는 "검증"이 아닌 "배움"의 기회
- 질문 위주의 리뷰 (지적이 아니라 제안)
- 좋은 사례 공유 및 문서화

---

## 5. 최종 원칙

개발 중에 의문이 생기면 다음 순서로 참고합니다:

1. [[company-vision.md]] - 회사 목표와 부합하는가?
2. [[engineering-principles.md]] - 핵심 원칙을 따르는가?
3. [[development-philosophy.md]] (이 문서) - 구체적 방법은?
4. [[engineering-governance.md]] - 거버넌스 규칙은?
5. **선례/문서** - 비슷한 상황의 선례가 있는가?

불확실할 때는 **PM에 질문** (의사결정이 필요한 경우) 또는 **Team Discussion** (여러 방안 검토 필요).