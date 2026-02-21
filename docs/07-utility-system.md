# 7. Utility System

[← 목차로 돌아가기](00-introduction.md)

---

## 7.1 이론적 배경

Utility System은 경제학의 효용 이론(Utility Theory)에서 영감을 받아, 각 행동에 대해 현재 상황을 고려한 효용 점수(Utility Score, 0~1)를 계산하고 가장 높은 점수의 행동을 선택하는 방식이다. Dave Mark의 2009년 저서 "Behavioral Mathematics for Game AI"가 이 분야를 체계화하였고, Response Curve를 통한 비선형적 점수 매핑이 핵심 기법이다.

## 7.2 핵심 특성

- **연속적 판단**: if-else 이진 판단이 아닌 연속적 점수 기반 의사결정
- **다요인 동시 고려**: 여러 요인을 response curve로 점수화하여 종합
- **약한 결합**: 새 행동 추가 시 기존 행동의 우선순위가 자동 재정렬
- **튜닝 어려움**: curve 파라미터 조정이 직관적이지 않을 수 있음
- **하이브리드 적합**: 단독보다는 BT/FSM과 결합하여 사용하는 경우가 많음

## 7.3 핵심 논문 및 레퍼런스

| 자료 | 설명 |
|------|------|
| **Dave Mark. "Behavioral Mathematics for Game AI" (Charles River Media, 2009)** | **Utility AI의 바이블**. Response curve, 행동 수학적 모델링을 체계화 |
| **Dave Mark & Kevin Dill. "Improving AI Decision Modeling Through Utility Theory" (GDC AI Summit, 2010)** | Utility AI를 게임 산업에 본격적으로 소개한 발표 |
| **Dave Mark & Kevin Dill. "Embracing the Dark Art of Mathematical Modeling in AI" (GDC, 2012)** | Utility AI 수학적 모델링 심화 발표 |
| **Dave Mark & Mike Lewis. "Building a Better Centaur: AI at Massive Scale" (GDC, 2015)** | Infinite Axis Utility System (IAUS) 아키텍처 공개 |
| **Bill Merrill. "Building Utility Decisions into Your Existing Behavior Tree" (Game AI Pro)** | BT에 Utility를 통합하는 하이브리드 접근법 |

## 7.4 관련 아티클

- Wikipedia: Utility System — https://en.wikipedia.org/wiki/Utility_system
- GDC Vault: "Improving AI Decision Modeling Through Utility Theory" 슬라이드 — https://media.gdcvault.com/gdc10/slides/MarkDill_ImprovingAIUtilityTheory.pdf
- The Shaggy Dev: "An Introduction to Utility AI" — https://shaggydev.com/2023/04/19/utility-ai/
- Forty Years of Code: "AI Decision-Making with Utility Scores" — https://mcguirev10.com/2019/01/03/ai-decision-making-with-utility-scores-part-1.html
