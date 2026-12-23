"""보너스 4. 이진 탐색 트리: 왼쪽 < 부모 < 오른쪽 규칙을 지키는 이진 트리입니다."""

from typing import Any

from bonus.binary_tree import TreeNode, inorder


class BinarySearchTree:
    """삽입, 탐색, 삭제를 합니다. 같은 값은 한 번만 저장합니다."""

    def __init__(self) -> None:
        self.root: TreeNode | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def insert(self, value: Any) -> bool:
        """넣었으면 True, 이미 있으면 False입니다."""
        if self.root is None:
            self.root = TreeNode(value)
            self._size += 1
            return True
        parent = self.root
        while True:  # 작으면 왼쪽, 크면 오른쪽으로 내려가며 빈자리를 찾습니다.
            if value == parent.value:
                return False
            child = parent.left if value < parent.value else parent.right
            if child is None:
                break
            parent = child
        if value < parent.value:
            parent.left = TreeNode(value)
        else:
            parent.right = TreeNode(value)
        self._size += 1
        return True

    def search(self, value: Any) -> bool:
        """있으면 True입니다. 한 번 비교할 때마다 한 층 내려갑니다."""
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def delete(self, value: Any) -> bool:
        """지웠으면 True, 없는 값이면 False입니다."""
        if not self.search(value):
            return False
        self.root = self._remove(self.root, value)
        self._size -= 1
        return True

    def sorted_values(self) -> list:
        """중위 순회 결과입니다. 규칙 때문에 작은 값부터 나옵니다."""
        return inorder(self.root)

    # node 아래에서 value를 지우고, 이 자리에 올 노드를 돌려줍니다.
    def _remove(self, node: TreeNode, value: Any) -> TreeNode | None:
        if value < node.value:
            node.left = self._remove(node.left, value)
        elif value > node.value:
            node.right = self._remove(node.right, value)
        elif node.left is None:  # 자식이 없거나 오른쪽만 있으면 오른쪽을 올립니다.
            return node.right
        elif node.right is None:  # 왼쪽만 있으면 왼쪽을 올립니다.
            return node.left
        else:  # 자식이 둘이면 오른쪽에서 가장 작은 값을 이 자리로 옮깁니다.
            smallest = node.right
            while smallest.left is not None:
                smallest = smallest.left
            node.value = smallest.value
            node.right = self._remove(node.right, smallest.value)
        return node
