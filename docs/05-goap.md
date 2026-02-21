# 5. GOAP (Goal-Oriented Action Planning)

[← 목차로 돌아가기](00-introduction.md)

---

## 5.1 이론적 배경

GOAP는 Jeff Orkin이 2003년 게임 F.E.A.R. 개발 중 고안한 아키텍처로, 1971년의 STRIPS(Stanford Research Institute Problem Solver) 계획 시스템을 게임/로봇에 적용한 것이다. 에이전트에게 현재 월드 상태, 목표 상태, 가능한 액션 목록을 주면, A* 탐색으로 목표까지의 최적 액션 시퀀스를 자동 생성한다.

F.E.A.R.의 AI는 단 3개의 FSM 상태(GoTo, Animate, UseSmartObject)와 GOAP 플래너의 조합으로 구현되었으며, 출시 당시 혁신적인 AI로 평가받았다.

## 5.2 핵심 특성

- **자동 계획 생성**: 행동 시퀀스를 수동으로 정의하지 않아도 됨
- **상황 적응적**: 월드 상태 변화 시 자동 재계획(replan)
- **약한 결합**: 액션 추가/제거가 다른 액션에 영향 없음
- **디버깅 어려움**: "왜 이 행동을 선택했는지" 추적이 복잡
- **계산 비용**: A* 탐색의 실시간 수행 → 성능 튜닝 필요

## 5.3 핵심 논문 및 레퍼런스

| 자료 | 설명 |
|------|------|
| **Orkin, Jeff. "Applying Goal-Oriented Action Planning to Games" (AI Game Programming Wisdom 2, 2003)** | **GOAP의 원저 논문**. STRIPS를 게임에 적용하는 방법론 |
| **Orkin, Jeff. "Three States and a Plan: The A.I. of F.E.A.R." (GDC 2006)** | F.E.A.R.의 AI 구현을 상세히 설명한 GDC 발표. FSM 3개 상태 + GOAP 조합 |
| **Fikes & Nilsson. "STRIPS: A New Approach to the Application of Theorem Proving to Problem Solving" (Artificial Intelligence, 1971)** | GOAP의 이론적 기반인 STRIPS 원저 |
| **Jacopin, E. "Game AI Planning Analytics: The Case of Three First Person Shooters" (2014)** | GOAP를 사용한 3개 FPS 게임의 AI 계획 분석 |

## 5.4 공식 라이브러리/GitHub

| 라이브러리 | 언어 | ⭐ Stars | 티어 | GitHub | 비고 |
|-----------|------|---------|------|--------|------|
| **GPGOAP** | C | <100 | ⚠️ | https://github.com/stolk/GPGOAP | 범용 GOAP. A* 기반 계획, Apache 2.0. GOAP 레퍼런스 구현으로 참고 가치 높음 |
| **cppGOAP** | C++ | <100 | ⚠️ | https://github.com/cpowell/cppGOAP | Jeff Orkin 논문에서 영감받은 C++ 구현 |
| **goap-py** | Python | — | ⚠️ | (검색: "goap python github") | Python GOAP 구현은 소규모 리포가 다수. 확립된 표준 없음 |
| *(삭제됨: ReGoap — C#/Unity, 관리 중단·저장소 삭제 요청됨)* | | | | |

> ⚠️ **참고**: GOAP는 특성상 대규모 범용 라이브러리보다 프로젝트별 커스텀 구현이 일반적이며, 확립된 표준 라이브러리가 없습니다.

## 5.5 관련 아티클

- Jeff Orkin — Google Scholar 프로필 — https://scholar.google.com/citations?user=6jeMM0sAAAAJ
- Semantic Scholar: "Three States and a Plan" — https://www.semanticscholar.org/paper/Three-States-and-a-Plan:-The-A.I.-of-F.E.A.R.-Orkin/012ef03d0f951092b8645b69aebdbce900ac03e4
- Semantic Scholar: "Applying GOAP to Games" — https://www.semanticscholar.org/paper/Applying-Goal-Oriented-Action-Planning-to-Games-Orkin/0c35d00a015c93bac68475e8e1283b02701ff46b
- PDF: "Three States and a Plan" — https://www.gamedevs.org/uploads/three-states-plan-ai-of-fear.pdf
- PDF: "Applying GOAP to Games" (CiteSeerX) — https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=0c35d00a015c93bac68475e8e1283b02701ff46b
- GDC Vault: "Three States and a Plan" (GDC 2006) — https://gdcvault.com/play/1013282/Three-States-and-a-Plan
- GDC Vault: "GOAP: Ten Years Old and No Fear!" (GDC 2015) — https://www.gdcvault.com/play/1022019/Goal-Oriented-Action-Planning-Ten
- Internet Archive: GDC 2006 Orkin 발표 아카이브 — https://archive.org/details/GDC2006Orkin
- Game Developer: "Building the AI of F.E.A.R. with GOAP" — https://www.gamedeveloper.com/design/building-the-ai-of-f-e-a-r-with-goal-oriented-action-planning
