# 6. HTN (Hierarchical Task Network)

[← 목차로 돌아가기](00-introduction.md)

---

## 6.1 이론적 배경

HTN은 약 40년 역사를 가진 AI 계획 기법으로, 고수준 작업(Compound Task)을 Method를 통해 하위 작업(Subtask)으로 분해(decompose)하고, 이를 반복하여 직접 실행 가능한 원시 작업(Primitive Task)까지 도달하는 방식이다. BT와 유사한 계층 구조를 가지지만, HTN은 "계획 생성"에 초점이 있고 BT는 "실행 제어"에 초점이 있다.

## 6.2 핵심 특성

- **도메인 지식 내장**: Method가 도메인 전문가의 지식을 구조적으로 반영
- **GOAP보다 예측 가능**: 분해 경로가 명시적이므로 디버깅이 상대적으로 용이
- **BT보다 낮은 반응성**: 계획 생성 후 실행하므로 동적 환경 대응이 느림
- **HDDL**: Hierarchical Domain Definition Language — HTN 문제를 표현하는 표준 언어

## 6.3 핵심 논문 및 레퍼런스

| 자료 | 설명 |
|------|------|
| **Georgievski & Aiello. "An Overview of Hierarchical Task Network Planning" (arXiv:1403.7426, 2014)** | **HTN 종합 서베이**. 40년 역사의 HTN을 형식 모델, 탐색 공간, 플래너 비교 등으로 체계적 정리 |
| **Nau et al. "SHOP2: An HTN Planning System" (JAIR, 2003)** | 가장 유명한 HTN 플래너 SHOP2의 논문 |
| **Hoeller et al. "HDDL: An Extension to PDDL for Expressing Hierarchical Planning Problems" (AAAI, 2020)** | HTN을 위한 표준 도메인 정의 언어 HDDL 제안 |
| **Chen et al. "Learning Hierarchical Task Networks with Preferences from Unannotated Demonstrations" (CoRL, 2021)** | 시연으로부터 HTN을 자동 학습하는 CircuitHTN 알고리즘 |
| **Hayes & Scassellati. "Autonomously Constructing Hierarchical Task Networks for Planning and HRC" (ICRA, 2016)** | 인간-로봇 협업을 위한 자율적 HTN 구성 |
| **UHTP: "User-Aware Hierarchical Task Planning for Communication-Free, Mutually-Adaptive HRC" (ACM THRI, 2023)** | HTN 기반 인간-로봇 상호 적응 협업 프레임워크 |
| **"Recent Trends in Task and Motion Planning for Robotics: A Survey" (ACM Computing Surveys, 2023)** | TAMP 서베이. HTN과 BT를 포함한 최신 동향 |

## 6.4 공식 라이브러리/GitHub

| 라이브러리 | 언어 | ⭐ Stars | 티어 | GitHub/Link | 비고 |
|-----------|------|---------|------|-------------|------|
| **SHOP2/JSHOP2** | Lisp/Java | — | ✅ (학술 표준) | https://www.cs.umd.edu/projects/shop/ | 가장 유명한 HTN 플래너. 학술계 사실상 표준 |
| **GTPyhop** | Python | <100 | ⚠️ | https://github.com/dananau/GTPyhop | pyhop의 후속. Goal-Task Planning. 교육/연구용 |
| **pyhop** | Python | <100 | ⚠️ | https://bitbucket.org/dananau/pyhop | 교육용 경량 HTN 플래너 |

> ⚠️ **참고**: HTN은 학술 연구 중심이어서 GitHub 스타가 낮더라도 논문 인용 수 기준으로는 높은 영향력을 가집니다.

## 6.5 관련 아티클

- arXiv: HTN Overview — https://arxiv.org/abs/1403.7426
- Game AI Pro Chapter 12: "Exploring HTN Planners through Example" — https://www.gameaipro.com/GameAIPro/GameAIPro_Chapter12_Exploring_HTN_Planners_through_Example.pdf
- GeeksforGeeks: HTN Planning in AI — https://www.geeksforgeeks.org/artificial-intelligence/hierarchical-task-network-htn-planning-in-ai/
