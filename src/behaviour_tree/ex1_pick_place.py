"""
예제 1: Pick & Place
=====================
시나리오: 로봇이 물건을 감지하고, 장애물을 피해 이동한 뒤, 집어서 적재한다.

작업 흐름:
    1. 물건이 감지되면 → 목표 위치(position)로 이동 시작
    2. 이동 중 장애물이 생기면 → EternalGuard가 이동을 즉시 중단 (FAILURE)
    3. 목표 위치 도달 → 그리퍼로 물건 집기
    4. 물건을 집은 뒤 → 적재 위치로 이동 후 내려놓기
    5. 적재 완료 상태면 → Root Selector가 즉시 SUCCESS로 탈출 (재작업 방지)

트리 구조:
    Root (Selector, memory=False)
    ├── 이미 적재 완료? (조건)
    └── Pick & Place (Sequence, memory=False)
        ├── 물건 감지 (조건)          ← Blackboard: item_detected
        ├── EternalGuard [장애물 없음?]
        │   └── 목표 위치로 이동 (Action)   ← Blackboard: position, obstacle_detected
        ├── 물건 집기 (Action)              ← Blackboard: gripper_holding (WRITE)
        └── 물건 적재 (Action)              ← Blackboard: gripper_holding (WRITE)

Blackboard 키:
    - item_detected    (bool) : 카메라/센서가 물건을 인식했는지 여부
                                True  → 물건 감지됨, 작업 시작 가능
                                False → 물건 없음, Sequence 전체 FAILURE

    - obstacle_detected (bool): 이동 경로에 장애물이 있는지 여부
                                True  → EternalGuard가 이동 중단 (FAILURE 반환)
                                False → 경로 안전, 이동 계속

    - position          (str) : 로봇이 이동해야 할 목표 위치 식별자
                                실제 시스템에서는 좌표(x, y, z), 맵 상의 웨이포인트 ID,
                                또는 미리 정의된 named location 등으로 대체됨
                                이 예제에서는 단순화를 위해 문자열 식별자로 표현
                                예: "pickup_zone" → 물건이 있는 픽업 구역
                                    "drop_zone"   → 적재 구역
                                MoveToTarget 노드가 이 값을 읽어 목표 좌표를 결정

    - gripper_holding   (bool): 그리퍼가 현재 물건을 쥐고 있는지 여부
                                GripItem  → 집기 완료 시 True  로 설정
                                LoadItem  → 적재 완료 시 False 로 설정

    - loading_complete  (bool): 전체 적재 작업이 완료됐는지 여부
                                초기값 False, LoadItem 완료 시 True로 설정
                                IsLoadingComplete가 이 값을 읽어 재작업 방지
"""

import py_trees
from py_trees.behaviour import Behaviour
from py_trees.common import Access, Status
from py_trees.composites import Selector, Sequence
from py_trees.decorators import EternalGuard
from py_trees.trees import BehaviourTree

from utils import display_tree_struct

# ---------------------------------------------------------------------------
# Conditions
# ---------------------------------------------------------------------------


class IsLoadingComplete(Behaviour):
    """이미 적재가 완료된 상태인지 확인한다."""

    def setup(self, **kwargs):
        self.bb = self.attach_blackboard_client(name="IsLoadingComplete")
        # gripper_holding만으로는 초기 상태와 적재 완료 상태를 구분할 수 없어
        # loading_complete 별도 키로 판단
        self.bb.register_key("loading_complete", access=Access.READ)

    def update(self) -> Status:
        return Status.SUCCESS if self.bb.loading_complete else Status.FAILURE


class IsItemDetected(Behaviour):
    """물건이 감지됐는지 확인한다."""

    def setup(self, **kwargs):
        self.bb = self.attach_blackboard_client(name="IsItemDetected")
        self.bb.register_key("item_detected", access=Access.READ)

    def update(self) -> Status:
        return Status.SUCCESS if self.bb.item_detected else Status.FAILURE


# ---------------------------------------------------------------------------
# Actions
# ---------------------------------------------------------------------------


class MoveToTarget(Behaviour):
    """목표 위치로 이동한다. tick_duration 틱 동안 RUNNING 후 SUCCESS."""

    # 실제 시스템에서는 current_position과 target position을 비교해 도착 여부를 판단
    # 이 예제에서는 tick 카운터로 이동 시간을 시뮬레이션
    TICK_DURATION = 3

    def setup(self, **kwargs):
        self.bb = self.attach_blackboard_client(name="MoveToTarget")
        self.bb.register_key("position", access=Access.READ)

    def initialise(self):
        self._ticks = 0  # 이동 시작 시 카운터 초기화

    def update(self) -> Status:
        self._ticks += 1
        print(f"    [MoveToTarget] → {self.bb.position} ({self._ticks}/{self.TICK_DURATION}tick)")
        if self._ticks >= self.TICK_DURATION:
            return Status.SUCCESS
        return Status.RUNNING

    def terminate(self, new_status: Status):
        if new_status == Status.FAILURE:
            print("    [MoveToTarget] 장애물로 인해 이동 중단")


class GripItem(Behaviour):
    """물건을 집는다. 1틱 후 gripper_holding=True, SUCCESS 반환."""

    def setup(self, **kwargs):
        self.bb = self.attach_blackboard_client(name="GripItem")
        self.bb.register_key("gripper_holding", access=Access.WRITE)

    def initialise(self):
        pass

    def update(self) -> Status:
        self.bb.gripper_holding = True  # 집기 완료
        print("    [GripItem] 물건 집기 완료 → gripper_holding=True")
        return Status.SUCCESS

    def terminate(self, new_status: Status):
        pass


class LoadItem(Behaviour):
    """물건을 적재한다. 1틱 후 gripper_holding=False, loading_complete=True, SUCCESS 반환."""

    def setup(self, **kwargs):
        self.bb = self.attach_blackboard_client(name="LoadItem")
        self.bb.register_key("gripper_holding", access=Access.WRITE)
        self.bb.register_key("loading_complete", access=Access.WRITE)

    def initialise(self):
        pass

    def update(self) -> Status:
        self.bb.gripper_holding = False  # 물건 내려놓음
        self.bb.loading_complete = True  # 적재 완료 플래그
        print("    [LoadItem] 적재 완료 → gripper_holding=False, loading_complete=True")
        return Status.SUCCESS

    def terminate(self, new_status: Status):
        pass


# ---------------------------------------------------------------------------
# Tree
# ---------------------------------------------------------------------------


def build_tree() -> BehaviourTree:
    move = MoveToTarget("목표 위치로 이동")
    guarded_move = EternalGuard(
        name="장애물 감시 중 이동",
        child=move,
        condition=lambda blackboard: blackboard.obstacle_detected is False,
        blackboard_keys={"obstacle_detected"},
    )

    pick_and_place = Sequence("Pick & Place", memory=False)
    pick_and_place.add_children(
        [
            IsItemDetected("물건 감지"),
            guarded_move,
            GripItem("물건 집기"),
            LoadItem("물건 적재"),
        ]
    )

    root = Selector("Root", memory=False)
    root.add_children(
        [
            IsLoadingComplete("이미 적재 완료?"),
            pick_and_place,
        ]
    )

    tree = BehaviourTree(root=root)
    return tree


if __name__ == "__main__":
    # 블랙보드 접근기록 로깅 활
    py_trees.blackboard.Blackboard.enable_activity_stream()

    # Blackboard 초기값 설정
    bb = py_trees.blackboard.Client(name="Init")
    bb.register_key("item_detected", access=Access.WRITE)
    bb.register_key("obstacle_detected", access=Access.WRITE)
    bb.register_key("position", access=Access.WRITE)
    bb.register_key("gripper_holding", access=Access.WRITE)
    bb.register_key("loading_complete", access=Access.WRITE)
    bb.item_detected = True
    bb.obstacle_detected = False
    bb.position = "pickup_zone"
    bb.gripper_holding = False
    bb.loading_complete = False

    tree = build_tree()
    tree.setup()

    for i in range(10):
        print(f"\n--- tick {i + 1} ---")
        tree.tick()
        print(py_trees.display.ascii_tree(tree.root, show_status=True))
        if tree.root.status == Status.SUCCESS:
            break

    display_tree_struct(tree.root)

    print(py_trees.display.unicode_blackboard_activity_stream())
