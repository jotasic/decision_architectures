# 3. Subsumption Architecture

[← 목차로 돌아가기](00-introduction.md)

---

## 3.1 이론적 배경

1986년 MIT AI Lab의 Rodney Brooks가 제안한 반응형 로봇 제어 아키텍처이다. 전통적 AI의 "Sense-Model-Plan-Act" 파이프라인을 비판하며, 내부 세계 모델(world model) 없이 센서-액추에이터의 직접 결합으로 지능이 창발(emerge)할 수 있다고 주장하였다. 핵심 철학은 "The world is its own best model" — 세계 자체가 가장 좋은 모델이다.

## 3.2 핵심 특성

- **계층적 행동 레이어**: 하위 레이어(장애물 회피) → 상위 레이어(목표 탐색)
- **억제(Suppress) / 포섭(Subsume)**: 상위 레이어가 하위 레이어의 출력을 억제하거나 대체
- **각 레이어는 독립적 FSM으로 구현**: Augmented Finite State Machine (AFSM) 사용
- **점진적 개발**: 하위 레이어만으로도 동작 가능, 상위 레이어를 점진적으로 추가

## 3.3 핵심 논문 및 레퍼런스

| 자료 | 설명 |
|------|------|
| **Brooks, R.A. "A Robust Layered Control System for a Mobile Robot" (IEEE Journal of Robotics and Automation, 1986)** | **Subsumption의 원저 논문**. 13,600+ 인용. 계층적 반응형 제어의 기초를 정립 |
| **Brooks, R.A. "Intelligence Without Representation" (Artificial Intelligence, 1991)** | "표현 없는 지능" 선언. 기호주의 AI를 정면으로 비판한 영향력 있는 논문 |
| **Brooks, R.A. "Elephants Don't Play Chess" (Robotics and Autonomous Systems, 1990)** | 행동 기반 로보틱스의 철학적 토대를 제시 |
| **Connell, J.H. "Creature Building with the Subsumption Architecture" (IJCAI-87)** | 로봇 Tom을 Subsumption으로 제작한 실무 사례 |
| **Amir & Maynard-Reid. "Logic-based Subsumption Architecture"** | Subsumption을 논리적으로 형식화하고 정리한 논문 |

## 3.4 대표 로봇

- **Allen** (1986) — 최초의 Subsumption 로봇, 장애물 회피 + 랜덤 방황
- **Herbert** — 캔 수집 로봇
- **Genghis** (1988) — 6족 곤충형 보행 로봇
- **Roomba (iRobot)** — Brooks가 공동 창립한 iRobot의 로봇 청소기, Subsumption 원칙 적용

## 3.5 관련 아티클

- Wikipedia: Subsumption Architecture — https://en.wikipedia.org/wiki/Subsumption_architecture
- "Robot Mind or Robot Body: Whatever Happened to the Subsumption Architecture?" — https://www.artificialhumancompanions.com/robot-mind-robot-body-whatever-happened-subsumption-architecture/
- Brooks' CSAIL page — https://people.csail.mit.edu/brooks/
