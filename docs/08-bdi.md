# 8. BDI (Belief-Desire-Intention)

[← 목차로 돌아가기](00-introduction.md)

---

## 8.1 이론적 배경

BDI는 철학자 Michael Bratman의 인간 실천적 추론(practical reasoning) 이론에 기반한 에이전트 아키텍처이다. 에이전트가 Belief(세상에 대한 지식), Desire(달성하고 싶은 목표), Intention(실행하기로 결정한 계획)의 세 가지 정신 상태를 가지며, 이들의 상호작용으로 의사결정이 이루어진다.

## 8.2 핵심 특성

- **인간 추론 모델링**: 인간의 의사결정 과정을 가장 가깝게 모사
- **멀티에이전트 적합**: 각 에이전트가 독립적인 BDI 구조를 가짐
- **계획 재수립**: 환경 변화에 따라 Belief 갱신 → Intention 재평가
- **높은 구현 복잡도**: 세 가지 정신 상태의 관리 및 상호작용 설계가 어려움

## 8.3 핵심 논문 및 레퍼런스

| 자료 | 설명 |
|------|------|
| **Bratman, M.E. "Intention, Plans, and Practical Reason" (Harvard University Press, 1987)** | BDI의 철학적 토대. 인간의 실천적 추론에서 intention의 역할 |
| **Rao & Georgeff. "BDI Agents: From Theory to Practice" (ICMAS, 1995)** | BDI를 소프트웨어 에이전트 아키텍처로 형식화한 핵심 논문 |
| **Wooldridge, M. "An Introduction to MultiAgent Systems" (Wiley, 2009)** | 멀티에이전트 시스템의 표준 교과서. BDI를 포함한 에이전트 아키텍처 전반을 다룸 |

## 8.4 공식 라이브러리/GitHub

| 라이브러리 | 언어 | ⭐ Stars | 티어 | 링크 | 비고 |
|-----------|------|---------|------|------|------|
| **Jason** | Java (AgentSpeak) | ~200 | ✅ | https://github.com/jason-lang/jason | BDI 에이전트 프로그래밍 플랫폼. AgentSpeak 언어 기반. 학술계 표준 |
| **JACK** | Java | — | ✅ (상용) | https://aosgrp.com/products/jack/ | 상용 BDI 에이전트 플랫폼 |
| **Jadex** | Java | — | ✅ (학술) | https://www.activecomponents.org/ | JADE 기반 BDI 에이전트 프레임워크 |

> ⚠️ **참고**: BDI는 멀티에이전트 시스템 학술 분야 중심이라 스타 수보다 학술적 채택률이 중요합니다.
