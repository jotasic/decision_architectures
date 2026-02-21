# 9. 하이브리드 결합 패턴

[← 목차로 돌아가기](00-introduction.md)

---

## 9.1 HFSM + BT (창고 로봇에 가장 적합)

```
HFSM (상위 모드 관리)
├── [Operational] → BT로 미션 행동 제어
│   └── py_trees: Pick, Place, Navigate, Avoid
├── [Emergency]  → 단순 FSM (E-Stop, SafeReturn)
└── [Maintenance] → FSM (Manual Control, Diagnostics)
```

- **관련 논문**: Iovino et al. (2024)의 BT vs FSM 비교에서, 복잡도 증가 시 BT 유지가 FSM보다 용이함을 실증
- **구현**: `transitions` (HierarchicalMachine) + `py_trees`

## 9.2 BT + GOAP

- BT의 특정 서브트리에서 GOAP 플래너를 호출
- BT가 반응성 제공 + GOAP가 동적 계획 제공
- **관련 논문**: "GOBT: A Synergistic Approach to Game AI Using Goal-Oriented and Utility-Based Planning in Behavior Trees" (JMIS, 2024)

## 9.3 3-Layer Architecture

```
Layer 3: Deliberator (계획 수립 — HTN, GOAP)
Layer 2: Sequencer (행동 시퀀싱 — BT, FSM)
Layer 1: Controller (반응형 제어 — PID, 장애물 회피)
```

- **관련 논문**: Ingrand & Ghallab. "Deliberation for Autonomous Robots: A Survey" (Artificial Intelligence, 2017)
  - 5가지 숙의 기능 정의: Planning, Acting, Monitoring, Observing, Learning

## 9.4 BT + LLM (최신 트렌드)

- LLM이 자연어 명령을 해석하여 BT 구조를 동적으로 생성/수정
- **관련 논문**: Chekam et al. "Interpretable Robot Control via Structured Behavior Trees and LLMs" (arXiv:2508.09621, 2025)
  - 평균 94% cognition-to-execution 정확도 달성
