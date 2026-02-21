# 로봇/에이전트 의사결정 아키텍처 — 딥 레퍼런스 종합 문서

> 작성 목적: FSM, HFSM, BT, GOAP, HTN, Subsumption, Utility System, BDI 등
> 로봇 및 에이전트 의사결정 아키텍처의 이론적 기반, 핵심 논문, 공식 구현체, 실무 적용 사례를 포괄적으로 정리

---

## 목차

1. [FSM (Finite State Machine)](./01-fsm.md)
2. [HFSM (Hierarchical FSM)](./02-hfsm.md)
3. [Subsumption Architecture](./03-subsumption.md)
4. [BT (Behavior Tree)](./04-bt.md)
5. [GOAP (Goal-Oriented Action Planning)](./05-goap.md)
6. [HTN (Hierarchical Task Network)](./06-htn.md)
7. [Utility System](./07-utility-system.md)
8. [BDI (Belief-Desire-Intention)](./08-bdi.md)
9. [하이브리드 결합 패턴](./09-hybrid.md)
10. [포괄 비교표](#10-포괄-비교표)
11. [창고 로봇 적용 권장사항 (by AI)](#11-창고-로봇-적용-권장사항-by-ai)

---

## 📊 라이브러리 스타 기준 티어 요약

> 스타 기준 (2026-02 기준): 🏆 1,000+ (프로덕션 검증) · ✅ 100~999 (활발한 커뮤니티) · ⚠️ 100 미만 (개인/실험적/교육용)

| 티어 | 라이브러리 | 언어 | ⭐ Stars | 아키텍처 | GitHub |
|------|-----------|------|---------|----------|--------|
| 🏆 | **XState** | TypeScript | ~29.2k | FSM/Statechart | [statelyai/xstate](https://github.com/statelyai/xstate) |
| 🏆 | **transitions** | Python | ~6.1k | FSM/HFSM | [pytransitions/transitions](https://github.com/pytransitions/transitions) |
| 🏆 | **BehaviorTree.CPP** | C++ | ~3.8k | BT | [BehaviorTree/BehaviorTree.CPP](https://github.com/BehaviorTree/BehaviorTree.CPP) |
| 🏆 | **python-statemachine** | Python | ~1.2k | FSM/Statechart | [fgmacedo/python-statemachine](https://github.com/fgmacedo/python-statemachine) |
| ✅ | **Groot** | C++ (GUI) | ~868 | BT (에디터) | [BehaviorTree/Groot](https://github.com/BehaviorTree/Groot) |
| ✅ | **HFSM2** | C++ | ~570 | HFSM | [andrew-gresyk/HFSM2](https://github.com/andrew-gresyk/HFSM2) |
| ✅ | **py_trees** | Python | ~340 | BT | [splintered-reality/py_trees](https://github.com/splintered-reality/py_trees) |
| ✅ | **Jason** | Java | ~200 | BDI | [jason-lang/jason](https://github.com/jason-lang/jason) |
| ✅ | **py_trees_ros** | Python/ROS2 | ~108 | BT (ROS2) | [splintered-reality/py_trees_ros](https://github.com/splintered-reality/py_trees_ros) |
| ⚠️ | GPGOAP | C | <100 | GOAP | [stolk/GPGOAP](https://github.com/stolk/GPGOAP) |
| ⚠️ | cppGOAP | C++ | <100 | GOAP | [cpowell/cppGOAP](https://github.com/cpowell/cppGOAP) |
| ⚠️ | GTPyhop | Python | <100 | HTN | [dananau/GTPyhop](https://github.com/dananau/GTPyhop) |

> **해석 가이드**: ⚠️ 티어라도 GOAP·HTN처럼 니치 분야는 프로젝트별 커스텀 구현이 표준이므로, 스타 수가 곧 품질은 아닙니다. 학술 레퍼런스 구현(SHOP2, pyhop 등)은 논문 인용 수 기준으로 높은 영향력을 가집니다.

---

## 10. 포괄 비교표

| 아키텍처 | 패러다임 | 핵심 질문 | 반응성 | 모듈성 | 확장성 | 구현 난이도 | 디버깅 난이도 | 원저 |
|----------|----------|-----------|--------|--------|--------|-------------|--------------|------|
| **FSM** | Reactive | "지금 어떤 상태?" | 중 | 낮음 | 낮음 | ★☆☆ | ★☆☆ | Mealy/Moore (1950s) |
| **HFSM** | Reactive | "어떤 계층의 어떤 상태?" | 중 | 중 | 중 | ★★☆ | ★★☆ | Harel (1987) |
| **Subsumption** | Reactive | "어떤 레이어가 활성?" | 매우 높음 | 중 | 낮음 | ★★☆ | ★★★ | Brooks (1986) |
| **BT** | Hybrid | "지금 뭘 해야 해?" | 높음 | 높음 | 높음 | ★★☆ | ★★☆ | Isla, Champandard (~2005) |
| **GOAP** | Deliberative | "목표까지 최적 경로?" | 낮음 | 높음 | 높음 | ★★★ | ★★★ | Orkin (2003) |
| **HTN** | Deliberative | "이 작업을 어떻게 분해?" | 낮음 | 높음 | 높음 | ★★★ | ★★☆ | Sacerdoti (~1975) |
| **Utility** | Hybrid | "어떤 행동의 가치가 최고?" | 높음 | 중 | 중 | ★★☆ | ★★★ | Mark (2009) |
| **BDI** | Deliberative | "뭘 믿고, 원하고, 실행할까?" | 중 | 높음 | 높음 | ★★★ | ★★★ | Bratman (1987) |

---

## 11. 창고 로봇 적용 권장사항 (by AI)

### 권장 아키텍처: HFSM + BT 하이브리드

**이유**:
1. **모드 관리**: Operating/Emergency/Charging/Maintenance → HFSM이 자연스러움
2. **미션 내 복잡한 행동**: Pick/Place/Navigate/Avoid 조합 → BT의 모듈성이 필수
3. **안전**: E-Stop, 배터리 부족 등 공통 전이 → HFSM 상위 레벨에서 한 번만 정의
4. **확장성**: 새 미션 타입은 BT 서브트리만 추가하면 됨
5. **실시간 반응**: BT의 tick 기반 재평가로 동적 환경 대응

### 기술 스택

| 역할 | 라이브러리 | 이유 |
|------|-----------|------|
| HFSM | `transitions` (HierarchicalMachine) | 성숙한 라이브러리, 다이어그램 자동 생성, async 지원 |
| BT | `py_trees` | Python BT 표준, ROS2 통합, Blackboard, 시각화 |
| 통합 | HFSM 상태의 Execute에서 py_trees 트리를 tick | 두 라이브러리의 장점을 모두 활용 |

---

## 핵심 논문 Quick Reference

| # | 논문/자료 | 주제 | 링크 |
|---|----------|------|------|
| 1 | Brooks (1986) | Subsumption 원저 | IEEE RA-2 |
| 2 | Harel (1987) | Statechart (HFSM 기반) | Science of Computer Programming |
| 3 | Bratman (1987) | BDI 철학적 토대 | Harvard University Press |
| 4 | Fikes & Nilsson (1971) | STRIPS (GOAP 기반) | Artificial Intelligence |
| 5 | Orkin (2003, 2006) | GOAP + F.E.A.R. | [PDF](https://www.gamedevs.org/uploads/three-states-plan-ai-of-fear.pdf) / [Semantic Scholar](https://www.semanticscholar.org/paper/012ef03d0f951092b8645b69aebdbce900ac03e4) |
| 6 | Colledanchise & Ögren (2017) | BT 교과서 | https://arxiv.org/abs/1709.00084 |
| 7 | Iovino et al. (2022) | BT 서베이 | https://arxiv.org/abs/2005.05842 |
| 8 | Iovino et al. (2024) | BT vs FSM 비교 | https://arxiv.org/abs/2405.16137 |
| 9 | Georgievski & Aiello (2014) | HTN 서베이 | https://arxiv.org/abs/1403.7426 |
| 10 | Ingrand & Ghallab (2017) | 로봇 숙의 서베이 | Artificial Intelligence |
| 11 | Mark (2009) | Utility AI | Charles River Media |
| 12 | Cai et al. (2025) | 다중 로봇 BT | https://arxiv.org/abs/2502.18072 |
| 13 | Chekam et al. (2025) | LLM + BT | https://arxiv.org/abs/2508.09621 |

---

## 부록: 링크 검증 상태 (2026-02-21 기준)

| 상태 | 개수 | 비고 |
|------|------|------|
| ✅ 접근 확인 | 35+ | GitHub, arXiv, Wikipedia, Springer, Semantic Scholar 등 |
| ⚠️ 조건부 접근 | 2 | GDC Vault (무료/유료 구분), ResearchGate (봇 차단, 브라우저 직접 접근 필요) |
| ❌ Dead Link | 1 | Jeff Orkin MIT 페이지 → 대체 링크 6개 제공 |
| 🗑️ 삭제된 리포 | 1 | ReGoap (luxkun/ReGoap) — 관리 중단 |

> 검증되지 않은 일부 링크(XState, pyhop/bitbucket, JACK 상용 페이지 등)는 공식 프로젝트이므로 높은 확률로 유효하나, 접근 여부는 직접 확인 권장
