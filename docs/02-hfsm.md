# 2. HFSM (Hierarchical Finite State Machine)

[← 목차로 돌아가기](00-introduction.md)

---

## 2.1 이론적 배경

HFSM은 FSM의 State Explosion 문제를 해결하기 위해 상태를 계층적으로 중첩(nesting)하는 확장이다. UML Statechart(David Harel, 1987)에 이론적 기반을 두고 있으며, 상위 상태(Superstate)에서 정의한 전이가 모든 하위 상태에 자동 적용되는 것이 핵심이다.

## 2.2 핵심 특성

- **공통 전이 추상화**: 에러 처리, 비상정지 등을 상위 레벨에서 한 번만 정의
- **하위 상태 머신 재사용**: 독립적인 하위 FSM을 여러 상위 상태에서 재사용 가능
- **History State**: 하위 상태 머신의 마지막 상태를 기억하여 재진입 시 복원

## 2.3 핵심 논문 및 레퍼런스

| 자료 | 설명 |
|------|------|
| **David Harel. "Statecharts: A Visual Formalism for Complex Systems" (Science of Computer Programming, 1987)** | HFSM의 이론적 기반인 Statechart를 최초 정의. 계층, 직교(orthogonal), 히스토리 상태 개념 도입 |
| **Nirwan, D. "Hierarchical Finite State Machine for AI Acting Engine" (Towards Data Science, 2021)** | HFSM의 개념을 Pacman 에이전트로 설명하고 BT와 비교. Python 구현 제공 |
| **Stanford CS123 강의자료: "HFSM & Behavior Tree"** | HFSM과 BT의 비교를 체계적으로 정리한 대학 강의자료 |
| **"A Robot Architecture of Hierarchical Finite State Machine for Autonomous Mobile Manipulator" (2017, ResearchGate)** | 자율 이동 매니퓰레이터에 HFSM 아키텍처를 적용한 연구 |

## 2.4 공식 라이브러리/GitHub

| 라이브러리 | 언어 | ⭐ Stars | 티어 | GitHub/PyPI | 비고 |
|-----------|------|---------|------|-------------|------|
| **transitions (HierarchicalMachine)** | Python | ~6.1k | 🏆 | https://github.com/pytransitions/transitions | FSM에서 `HierarchicalMachine`으로 교체만으로 HFSM 전환. **가장 추천** |
| **HFSM** | C++ | ~570 | ✅ | https://github.com/andrew-gresyk/HFSM2 | 게임/로봇용 고성능 C++ HFSM. Header-only, Utility theory 지원 |
| **hfsm** | Python | <50 | ⚠️ | https://github.com/martinomiani/hfsm | HFSM 전용 경량 구현. 개인 프로젝트 |
| **pysm** | Python | <50 | ⚠️ | https://github.com/pgularski/pysm | FSM/HSM/PDA 통합 라이브러리. 개인 프로젝트 |
| **hierarchical-state-machine** | Python | — | ⚠️ | https://pypi.org/project/hierarchical-state-machine/ | JSON 기반 상태 머신 정의, 타이머 지원. PyPI only |
| **pyeds** | Python | — | ⚠️ | https://pypi.org/project/pyeds/ | UML 스펙 기반 HSM. PyPI only |

## 2.5 관련 아티클

- Towards Data Science: "Hierarchical Finite State Machine for AI Acting Engine" — https://towardsdatascience.com/hierarchical-finite-state-machine-for-ai-acting-engine-9b24efc66f2
- Stanford CS123 강의 PDF — https://web.stanford.edu/class/cs123/lectures/CS123_lec08_HFSM_BT.pdf
- Wikipedia: UML State Machine (Hierarchically Nested States) — https://en.wikipedia.org/wiki/UML_state_machine#Hierarchically_nested_states
