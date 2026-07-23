# 회사 비전 및 목표 (Company Vision)

## 1. 회사 존재 목적 (Mission)

우리 회사는 AI Native Software Development의 새로운 모델을 실증하고 확산하는 것을 사명으로 합니다.

**핵심 사명:**

> AI 에이전트들이 협업하는 자율적 개발 조직을 구축하여, 품질과 속도를 동시에 달성하는 소프트웨어 개발의 미래를 현실화한다.

**구체적 목표:**

- **재사용 가능한 AI 개발 프레임워크 구축**: 특정 프로젝트에만 적용되는 임시방편이 아닌, 장기적으로 확장 가능한 AI 개발 조직의 원칙 수립
- **AI-Human 협업 모델 확립**: PM(Human)의 전략적 의사결정과 AI의 자율적 실행이 조화로운 개발 체계 구현
- **제조 산업의 AI 혁신**: 머신러닝, 딥러닝, LLM 기반 솔루션으로 제조 산업의 의사결정과 운영을 혁신
- **AI 개발 커뮤니티 리더십**: AI Native 조직 설계와 운영 방식을 문서화하여 후속 프로젝트와 커뮤니티에 공유

---

## 2. 장기 비전 (Vision)

### 5년 후 모습

1. **다양한 프로젝트 포트폴리오**: 초기 제조 관련 4개 프로젝트에서 시작하여, 다양한 도메인의 10+ 프로젝트 개발
2. **자율적 AI 조직**: Human PM 1명이 10명 규모의 AI Agent 팀을 효과적으로 관리하는 조직 구현
3. **엔터프라이즈급 품질**: 자동화된 테스트, 모니터링, 거버넌스로 엔터프라이즈급 코드 품질 확보
4. **지속 가능한 개발**: 기술 부채 관리, 문서화, 지속적 개선으로 장기간 유지보수 가능한 시스템 구축

### 초기 단계(현재 ~ 12개월)

1. **제조 산업 AI 솔루션 4개 프로젝트**
  - Manufacturing ML Project: 예측 모델 개발
  - Manufacturing Decision Support System: 의사결정 지원 시스템
  - Manufacturing LLM Agent: LLM 기반 챗봇
  - Manufacturing Multi-Agent System: 복합 에이전트 시스템
2. **AI 개발 조직 기초 수립**
  - AI Native 개발 철학 정의
  - Human-AI 협업 프로세스 수립
  - 자동화된 거버넌스 체계 구현

---

## 3. AI Native 개발 철학

### 3.1 정의

AI Native가 단순히 "AI를 사용하는 개발"이 아닌, **"AI가 설계 주체(Design Agent)로 참여하는 개발"**을 의미합니다.


| 측면        | 기존 방식          | AI Native 방식               |
| --------- | -------------- | -------------------------- |
| **의사결정**  | 개발자가 모든 기술적 결정 | AI가 제안, PM이 전략적 결정         |
| **코드 작성** | 사람이 직접 작성      | AI가 자율적으로 작성, 사람은 검증       |
| **테스트**   | 수동/자동화 혼합      | 완전 자동화, AI가 coverage 관리    |
| **문서화**   | 사후 작성          | 사전 작성(Documentation First) |
| **개선**    | 발견 후 수정        | 예방적 설계                     |


### 3.2 핵심 가치

우리 회사의 AI Native 개발은 다음 4가지 핵심 가치를 추구합니다:

#### 1) **자율성(Autonomy)**

- AI 에이전트가 정의된 범위 내에서 최대한 독립적으로 의사결정하고 실행
- 사람의 개입은 전략적 레벨(Major/Critical 결정)에만 제한
- Minor/Medium 결정은 AI가 자율적으로 수행하고 사후 보고

#### 2) **투명성(Transparency)**

- 모든 의사결정 과정과 그 이유를 문서로 남김
- AI의 reasoning, proposal, 그 근거를 명확히 기록
- 추후 감시, 감사, 개선의 기초 자료

#### 3) **책임성(Accountability)**

- AI 에이전트도 생성한 산출물에 대해 책임을 가짐
- 버그, 품질 문제에 대해 추적 가능하고 책임 있는 수정 요구
- PM은 전략과 승인에 대해 책임, AI는 실행과 품질에 대해 책임

#### 4) **개선(Continuous Improvement)**

- 매 Sprint마다 프로세스와 품질을 평가하고 개선
- 실패 사례에서 학습하고 시스템에 반영
- 개발 효율, 코드 품질, 협업 프로세스를 지속적으로 최적화

---

## 4. 개발 철학 (Development Philosophy)

### 4.1 아키텍처 우선(Architecture First)

모든 개발은 실제 구현 전에 아키텍처 설계로 시작합니다.

- **왜**: 초기 설계 결함은 전체 프로젝트에 미치는 영향이 크고, 사후 수정 비용이 높음
- **언제**: 새 프로젝트, 주요 기능, 시스템 통합
- **누가**: AI가 초안, PM이 최종 승인

### 4.2 문서 우선(Documentation First)

코드를 작성하기 전에 요구사항, 설계, 인터페이스를 명확히 문서화합니다.

- **왜**: 문서가 사람과 AI 간의 공통 언어이자, 추후 유지보수의 기초
- **효과**: 재작업 감소, 커뮤니케이션 오류 방지, 지식 보존
- **포함 내용**: Specification, Design Document, API Contract, Test Plan

### 4.3 테스트 중심(Test-Driven Design)

테스트가 코드 품질과 기능 정확성의 보증입니다.

- **목표**: Unit Test 90% 이상, Integration Test 100%, E2E Test 주요 플로우 100%
- **책임**: AI가 테스트 작성, PM이 coverage와 품질 검증

### 4.4 단순성(Simplicity)

복잡성은 필요할 때만 도입합니다.

- **원칙**: "Three times rule" - 세 번 반복되면 추상화, 그 전에는 중복 허용
- **검증**: 코드 리뷰 시 불필요한 추상화나 과도한 최적화 제거

### 4.5 유지보수성(Maintainability)

현재의 구현 선택이 미래의 유지보수를 고려합니다.

- **원칙**: 초기 개발 시간 10%를 추가로 투자하여, 유지보수 시간 50% 절감
- **포함**: 명확한 코드, 완전한 문서, 명시적 설정, 제거 용이한 의존성

### 4.6 재사용성(Reusability)

코드, 아키텍처, 프로세스는 차후 프로젝트에서 재사용할 것을 고려합니다.

- **적용**: 특정 프로젝트에만 필요한 것과 일반화할 수 있는 것을 구분
- **효과**: 차후 프로젝트 개발 시간 40% 단축

---

## 5. 프로젝트 포트폴리오

### 5.1 초기 4개 프로젝트

#### Project 1: Manufacturing ML Project

**목표**: 제조 공정의 예측 모델 개발

- 부품 불량률 예측
- 설비 고장 예측
- 에너지 소비 최적화
**기술 스택**: Python, Pandas, Scikit-learn, XGBoost, LightGBM

#### Project 2: Manufacturing Decision Support System

**목표**: 제조 의사결정을 지원하는 BI/Analytics 시스템

- 실시간 생산 모니터링
- 이상 탐지 및 알림
- 최적화 제안
**기술 스택**: FastAPI, PostgreSQL, React, Grafana

#### Project 3: Manufacturing LLM Agent

**목표**: LLM 기반 챗봇으로 제조 정보 제공

- 자연어 질의 응답
- 공정 상담
- 문제 진단
**기술 스택**: Python, FastAPI, Claude API, LangGraph

#### Project 4: Manufacturing Multi-Agent System

**목표**: 여러 AI Agent가 협업하는 복합 시스템

- 예측 Agent (ML)
- 의사결정 Agent (Rule-based)
- 대화 Agent (LLM)
- 조율 Agent (Orchestrator)
**기술 스택**: Python, LangGraph, FastAPI

### 5.2 확장 기준

각 프로젝트 완료 후, 다음 프로젝트는 다음 기준으로 선정합니다:

1. **학습 가치**: 새로운 기술 또는 도메인 학습 기회
2. **재사용성**: 기존 프로젝트에서 재사용 가능한 컴포넌트 활용
3. **복잡도 증가**: 단계적으로 더 복잡한 시스템 도전
4. **포트폴리오 다양성**: 다양한 산업과 기술 영역 커버

---

## 6. 성공 기준

### 6.1 Organization Level 성공 기준

1. **자율성**: AI가 70% 이상의 minor/medium 결정을 자율적으로 수행
2. **품질**: 모든 코드 quality metric (coverage, complexity, maintainability)이 정의된 기준 충족
3. **속도**: PM이 비슷한 규모의 팀을 1/3 시간으로 관리
4. **확장성**: 새로운 프로젝트 시작 시 기초 인프라 재사용율 60% 이상

### 6.2 Project Level 성공 기준

1. **기능 완성**: 정의된 모든 feature 구현
2. **품질 달성**: 요구된 code coverage, performance, UX 목표 달성
3. **문서화**: 아키텍처, API, 배포, 운영 문서 100% 완성
4. **유지보수성**: 3개월 후 새로운 contributor가 1주일 내에 기여 가능

---

## 7. 참고 문서

- [[engineering-principles.md]] - 개발 원칙
- [[development-philosophy.md]] - 개발 철학 상세
- [[human-ai-collaboration.md]] - 역할 정의
- [[decision-making-policy.md]] - 의사결정 레벨

