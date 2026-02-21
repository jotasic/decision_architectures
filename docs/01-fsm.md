# 1. FSM (Finite State Machine)

[← 목차로 돌아가기](00-introduction.md)

---

## 1.1 이론적 배경

FSM은 유한한 수의 상태(State), 전이(Transition), 액션(Action)으로 구성된 계산 모델이다. 이론적 기원은 1950년대 오토마타 이론으로 거슬러 올라가며, Mealy Machine(출력이 현재 상태+입력에 의존)과 Moore Machine(출력이 현재 상태에만 의존)의 두 가지 형식이 존재한다.

로봇 제어에서 FSM은 "현재 상태 + 이벤트 → 다음 상태 + 액션" 패턴으로, 직관적이고 구현이 단순하여 수십 년간 산업용 로봇의 표준 제어 아키텍처로 사용되어 왔다.

## 1.2 핵심 특성

- **결정론적(Deterministic)**: 동일 상태 + 동일 입력 = 동일 결과
- **State Explosion 문제**: N개 상태 → 최대 N×(N-1)개 전이 가능
- **강한 결합(Coupling)**: 상태 간 전이 조건이 서로 의존 → 재사용성 낮음
- **인과적 실행(Causal Execution)**: 현재 상태의 실행은 과거 이벤트 이력에 의존

## 1.3 핵심 논문 및 레퍼런스

| 자료 | 설명 |
|------|------|
| **Hopcroft, Motwani, Ullman. "Introduction to Automata Theory, Languages, and Computation" (3rd ed., 2007)** | 오토마타 이론의 고전적 교과서. FSM의 수학적 형식 정의의 표준 |
| **Balogh & Obdržálek. "Using Finite State Machines in Introductory Robotics" (RiE 2018, Springer)** | 교육용 로보틱스에서 FSM 적용 방법론. FSM이 복잡도 증가에도 효과적임을 실증 |
| **Hussain, Zielinska, Hexel. "Finite state automaton based control system for walking machines" (2019)** | Logic-Labelled FSM(LLFSM)을 6족 보행 로봇 제어에 적용. 실시간 FSM 제어의 실제 사례 |
| **Grizzle et al. "A Finite-State Machine for Accommodating Unexpected Large Ground-Height Variations in Bipedal Robot Walking"** | 이족 보행 로봇 MABEL에서 FSM 기반 보행 컨트롤러 설계 |

## 1.4 공식 라이브러리/GitHub

> **스타 기준 티어**: 🏆 1,000+ (프로덕션 검증) · ✅ 100~999 (활발한 커뮤니티) · ⚠️ 100 미만 (개인/실험적)

| 라이브러리 | 언어 | ⭐ Stars | 티어 | GitHub | 비고 |
|-----------|------|---------|------|--------|------|
| **XState** | TypeScript | ~29.2k | 🏆 | https://github.com/statelyai/xstate | Statechart 기반, 시각적 에디터 제공 |
| **transitions** | Python | ~6.1k | 🏆 | https://github.com/pytransitions/transitions | 가장 활발한 Python FSM 라이브러리. HFSM, async, 다이어그램 자동 생성 지원 |
| **python-statemachine** | Python | ~1.2k | 🏆 | https://github.com/fgmacedo/python-statemachine | 데코레이터 기반 간결한 API, Statechart 지원 |

## 1.5 관련 아티클

- Springer Chapter: "Finite State Machines" in *Elements of Robotics* — https://link.springer.com/chapter/10.1007/978-3-319-62533-1_4
- ResearchGate: "A Robot Architecture of Hierarchical Finite State Machine for Autonomous Mobile Manipulator" (2017) — https://www.researchgate.net/publication/318924520_A_Robot_Architecture_of_Hierarchical_Finite_State_Machine_for_Autonomous_Mobile_Manipulator
