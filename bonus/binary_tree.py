"""보너스 3. 이진 트리와 네 가지 순회(전위, 중위, 후위, 레벨)입니다."""

from typing import Any

from bonus.deque import Deque


class TreeNode:
    """값 하나와 왼쪽, 오른쪽 자식을 가리키는 칸입니다."""

    def __init__(self, value: Any) -> None:
        self.value = value
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


def from_level_order(values: list) -> TreeNode | None:
    """배열의 i번 값의 자식을 2i+1, 2i+2번 값으로 잇습니다(완전 이진 트리)."""
    if len(values) == 0:
        return None
    nodes: list = [None] * len(values)
    for i in range(len(values)):
        nodes[i] = TreeNode(values[i])
    for i in range(len(values)):
        left = 2 * i + 1
        if left < len(values):
            nodes[i].left = nodes[left]
        if left + 1 < len(values):
            nodes[i].right = nodes[left + 1]
    return nodes[0]


# 앞의 세 순회는 "나(부모)"를 언제 방문하느냐만 다릅니다.
def preorder(root: TreeNode | None) -> list:
    """전위: 부모 → 왼쪽 → 오른쪽"""
    result: list = []

    def visit(node: TreeNode | None) -> None:
        if node is not None:
            result.append(node.value)
            visit(node.left)
            visit(node.right)

    visit(root)
    return result


def inorder(root: TreeNode | None) -> list:
    """중위: 왼쪽 → 부모 → 오른쪽"""
    result: list = []

    def visit(node: TreeNode | None) -> None:
        if node is not None:
            visit(node.left)
            result.append(node.value)
            visit(node.right)

    visit(root)
    return result


def postorder(root: TreeNode | None) -> list:
    """후위: 왼쪽 → 오른쪽 → 부모"""
    result: list = []

    def visit(node: TreeNode | None) -> None:
        if node is not None:
            visit(node.left)
            visit(node.right)
            result.append(node.value)

    visit(root)
    return result


def levelorder(root: TreeNode | None) -> list:
    """레벨: 위층부터, 같은 층은 왼쪽부터. 먼저 줄 선 노드를 먼저 방문합니다(큐)."""
    result: list = []
    waiting = Deque()
    if root is not None:
        waiting.push_back(root)
    while len(waiting) > 0:
        node = waiting.pop_front()
        result.append(node.value)
        if node.left is not None:
            waiting.push_back(node.left)
        if node.right is not None:
            waiting.push_back(node.right)
    return result


def height(node: TreeNode | None) -> int:
    """뿌리에서 가장 깊은 노드까지의 층수입니다. 빈 트리는 0입니다."""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def draw(node: TreeNode | None, label: str = "", depth: int = 0) -> list:
    """들여쓰기로 트리 모양을 그립니다. L은 왼쪽 자식, R은 오른쪽 자식입니다."""
    if node is None:
        return []
    lines = ["  " * depth + label + str(node.value)]
    for line in draw(node.left, "L ", depth + 1):
        lines.append(line)
    for line in draw(node.right, "R ", depth + 1):
        lines.append(line)
    return lines
