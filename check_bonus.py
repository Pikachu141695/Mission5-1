"""보너스 확인: 동적 배열, 덱, 이진 트리 순회, 이진 탐색 트리를 차례로 봅니다."""

from bonus.binary_tree import (
    draw,
    from_level_order,
    height,
    inorder,
    levelorder,
    postorder,
    preorder,
)
from bonus.bst import BinarySearchTree
from bonus.deque import Deque
from bonus.dynamic_array import DynamicArray
from min_heap import MinHeap


def join(values: list) -> str:
    return " ".join(str(value) for value in values)


def contents(array: DynamicArray) -> str:
    return join([array.get(i) for i in range(len(array))])


def check_dynamic_array() -> None:
    print("== 1. 동적 배열 ==")
    array = DynamicArray()
    for value in [10, 20, 30, 40]:
        array.append(value)
    print(f"10 20 30 40 추가: 저장 {len(array)}개, 칸 {array.capacity}개")
    array.append(50)  # 칸이 꽉 차 있어 먼저 두 배로 넓힙니다.
    print(f"50 추가: 저장 {len(array)}개, 칸 {array.capacity}개")
    array.replace(2, 99)
    print(f"2번 값을 99로 변경: {contents(array)}")
    print(f"pop 결과 {array.pop()}: 저장 {len(array)}개, 칸 {array.capacity}개")


def check_deque() -> None:
    print("== 2. 덱 ==")
    line = Deque()
    line.push_back("B")
    line.push_back("C")
    line.push_front("A")
    print(f"뒤에 B, C를 넣고 앞에 A를 넣음: 맨 앞 {line.peek_front()}, 맨 뒤 {line.peek_back()}")

    stack, queue = Deque(), Deque()
    for letter in ["A", "B", "C"]:
        stack.push_back(letter)
        queue.push_back(letter)
    print("스택처럼 (뒤에 넣고 뒤에서 꺼냄):", join([stack.pop_back() for _ in range(3)]))
    print("큐처럼 (뒤에 넣고 앞에서 꺼냄):", join([queue.pop_front() for _ in range(3)]))


def check_binary_tree() -> None:
    print("== 3. 이진 트리 ==")
    heap = MinHeap()
    for priority in [70, 60, 50, 40, 30, 20, 10]:
        heap.push(priority, None)
    # 힙이 안에 가진 배열을 보여 주려고 읽기만 합니다.
    array = [priority for priority, _ in heap._items]
    root = from_level_order(array)
    print("최소 힙에 넣은 순서: 70 60 50 40 30 20 10")
    print("힙 배열:", join(array))
    print("배열로 만든 트리:")
    print("\n".join(draw(root)))
    print("전위 순회:", join(preorder(root)))
    print("중위 순회:", join(inorder(root)))
    print("후위 순회:", join(postorder(root)))
    print("레벨 순회:", join(levelorder(root)))


def build(values: list) -> BinarySearchTree:
    tree = BinarySearchTree()
    for value in values:
        tree.insert(value)
    print(f"넣은 순서 {join(values)} -> 높이 {height(tree.root)}")
    print("\n".join(draw(tree.root)))
    print("중위 순회:", join(tree.sorted_values()))
    return tree


def check_bst() -> None:
    print("== 4. 이진 탐색 트리 ==")
    tree = build([50, 30, 70, 20, 40, 60, 80])
    print(f"60 탐색: {tree.search(60)}, 65 탐색: {tree.search(65)}")
    for value, case in [(20, "자식 없음"), (30, "자식 1개"), (50, "자식 2개")]:
        tree.delete(value)
        print(f"{value} 삭제({case}) 뒤 중위 순회: {join(tree.sorted_values())}")
    print("삭제 뒤 모양:")
    print("\n".join(draw(tree.root)))
    build([20, 30, 40, 50, 60, 70, 80])


def main() -> None:
    check_dynamic_array()
    check_deque()
    check_binary_tree()
    check_bst()


if __name__ == "__main__":
    main()
