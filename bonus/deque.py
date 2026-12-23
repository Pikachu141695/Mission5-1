"""보너스 2. 덱(deque): 앞과 뒤 양쪽에서 넣고 뺄 수 있는 줄입니다."""

from typing import Any

from linked_list import LinkedList


class Deque:
    """실제 일은 LinkedList가 합니다. 덱은 그중 양 끝을 다루는 연산만 열어 둡니다."""

    def __init__(self) -> None:
        self._items = LinkedList()

    def __len__(self) -> int:
        return len(self._items)

    def push_front(self, value: Any) -> None:
        self._items.insert_front(value)

    def push_back(self, value: Any) -> None:
        self._items.insert_back(value)

    # 빈 덱에서 꺼내면 LinkedList가 IndexError를 냅니다.
    def pop_front(self) -> Any:
        return self._items.delete_front()

    def pop_back(self) -> Any:
        return self._items.delete_back()

    # 보기만 하고 빼지는 않습니다.
    def peek_front(self) -> Any:
        if self._items.head is None:
            raise IndexError("빈 덱입니다.")
        return self._items.head.value

    def peek_back(self) -> Any:
        if self._items.tail is None:
            raise IndexError("빈 덱입니다.")
        return self._items.tail.value
