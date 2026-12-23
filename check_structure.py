"""구조 확인: 연결 리스트의 양방향 순회와 최소 힙의 꺼내는 순서를 봅니다."""

from linked_list import LinkedList
from min_heap import MinHeap


def show(title: str, items: LinkedList) -> None:
    print(title)
    print("  앞에서:", " ".join(items.iter_forward()))
    print("  뒤에서:", " ".join(items.iter_backward()))


def check_linked_list() -> None:
    items = LinkedList()
    items.insert_back("A")
    items.insert_back("B")
    middle = items.insert_back("C")
    last_but_one = items.insert_back("D")
    items.insert_back("E")
    show("처음", items)

    items.remove(middle)  # 받아 둔 노드로 탐색 없이 지웁니다.
    show("가운데 C 삭제", items)

    items.move_to_front(last_but_one)
    show("D를 맨 앞으로 이동", items)


def check_min_heap() -> None:
    heap = MinHeap()
    heap.push(30, "세 번째")
    heap.push(10, "첫 번째")
    heap.push(50, "다섯 번째")
    heap.push(20, "두 번째")
    heap.push(40, "네 번째")
    print("힙에 넣은 순서: 30 10 50 20 40")
    print("꺼낸 순서:")
    while len(heap) > 0:
        priority, value = heap.pop()
        print(f"  {priority} {value}")


def main() -> None:
    check_linked_list()
    check_min_heap()


if __name__ == "__main__":
    main()
