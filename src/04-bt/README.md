# 04-bt: Behaviour Tree

> 리서치 문서: [docs/04-bt.md](../../docs/04-bt.md)

`py_trees` 라이브러리를 사용해 Behaviour Tree의 핵심 개념을 학습하는 폴더입니다.

## 파일 구성

| 파일 | 설명 |
|------|------|
| `basic.ipynb` | BT 핵심 개념 실습 노트북 (Composite, Decorator, Blackboard, 실행 패턴 등) |
| `utils.py` | 노트북에서 공통으로 사용하는 트리 시각화 유틸리티 |

## 라이브러리

### py_trees

- **GitHub**: https://github.com/splintered-reality/py_trees
- **문서**: https://py-trees.readthedocs.io/
- **버전**: `pyproject.toml` 참고

Python BT 구현의 사실상 표준 라이브러리. Composite(Sequence/Selector/Parallel), Decorator, Blackboard, 시각화를 모두 지원한다.

## 핵심 개념 요약

### 노드 타입

| 타입 | 클래스 | 설명 |
|------|--------|------|
| Composite | `Sequence` | 자식을 순서대로 실행. 하나라도 FAILURE면 즉시 FAILURE (AND 논리) |
| Composite | `Selector` | 자식을 순서대로 실행. 하나라도 SUCCESS면 즉시 SUCCESS (OR 논리) |
| Composite | `Parallel` | 자식을 동시에 실행. policy에 따라 성공/실패 판정 |
| Decorator | `Inverter` | SUCCESS ↔ FAILURE 반전 |
| Decorator | `Retry` | FAILURE 시 N번 재시도 |
| Decorator | `Timeout` | 지정 시간 내 미완료 시 FAILURE |

### 커스텀 노드 작성

```python
from py_trees.behaviour import Behaviour
from py_trees.common import Status

class MyBehaviour(Behaviour):
    def setup(self, **kwargs):
        # Blackboard 등 초기화 (BehaviourTree.setup() 호출 시 실행)
        pass

    def initialise(self):
        # INVALID → RUNNING 진입 시 1회 실행
        pass

    def update(self) -> Status:
        # 매 tick마다 실행. 반드시 Status를 반환해야 함
        return Status.SUCCESS

    def terminate(self, new_status: Status):
        # SUCCESS/FAILURE로 끝나거나 중단될 때 실행
        pass
```

### 트리 실행

```python
import py_trees

# 트리 구성
root = py_trees.composites.Sequence(name="Root", memory=True)
root.add_children([MyBehaviour("A"), MyBehaviour("B")])

# 반드시 BehaviourTree로 감싸기
tree = py_trees.trees.BehaviourTree(root=root)
tree.setup()   # 모든 노드의 setup() 전파

# 수동 tick
tree.tick()

# 주기적 tick
tree.tick_tock(period_ms=100)
```

### Blackboard (노드 간 데이터 공유)

```python
from py_trees.common import Access

class Writer(Behaviour):
    def setup(self, **kwargs):
        self.bb = self.attach_blackboard_client(name="Writer")
        self.bb.register_key("robot/status", access=Access.WRITE)

    def update(self):
        self.bb.robot.status = "idle"
        return Status.SUCCESS

class Reader(Behaviour):
    def setup(self, **kwargs):
        self.bb = self.attach_blackboard_client(name="Reader")
        self.bb.register_key("robot/status", access=Access.READ)

    def update(self):
        status = self.bb.robot.status
        return Status.SUCCESS
```

> `attach_blackboard_client()`는 반드시 `setup()`에서 호출해야 한다. `__init__`에서 호출하면 안 됨.

### `memory` 파라미터

```python
# memory=True: RUNNING이었던 자식부터 재개 (이전 SUCCESS 기억)
Sequence("name", memory=True)

# memory=False: 매 tick마다 첫 번째 자식부터 재평가
Sequence("name", memory=False)
```

### utils.py — `display_tree_struct`

노트북에서 트리를 SVG + ASCII로 렌더링하는 헬퍼.

```python
from utils import display_tree_struct

display_tree_struct(root)                            # SVG + ASCII 모두 출력
display_tree_struct(root, show_tree=False)           # ASCII만
display_tree_struct(root, show_title=False, show_tree=False)  # ASCII만, 제목 없음
```

## 주요 패턴

### 기본 패턴

```
Selector (memory=False)          ← 루트
├── 이미 완료됐는가? (조건)       ← 빠른 탈출
└── Sequence (memory=False)      ← 실제 작업
    ├── 선행 조건 확인 (조건)
    └── 목표 수행 (Action)
```

### 우선순위 패턴

```
Selector (memory=False)
├── Sequence — 긴급 처리          ← 우선순위 높음
│   ├── 긴급 조건? (조건)
│   └── 긴급 대응 (Action)
└── Sequence — 일반 작업          ← 우선순위 낮음
    ├── 작업 조건? (조건)
    └── 작업 수행 (Action)
```

### 병렬 모니터링 패턴

```
Parallel (SuccessOnOne)
├── Sequence — 실제 작업
│   ├── 이동 (Action)
│   └── 목표 수행 (Action)
└── Timeout (N초)                ← 시간 초과 시 전체 중단
```
