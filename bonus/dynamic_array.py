"""보너스 1. 동적 배열: 칸이 꽉 차면 두 배 크기의 새 배열로 옮기는 배열입니다."""

from typing import Any

INITIAL_CAPACITY = 4


class DynamicArray:
    """칸 수가 정해진 배열 [None] * n을 필요할 때 두 배짜리로 바꿔 씁니다.

    파이썬 list가 스스로 늘어나는 기능은 쓰지 않고, 칸 번호로만 읽고 씁니다.
    """

    def __init__(self) -> None:
        self._slots: list[Any] = [None] * INITIAL_CAPACITY
        self._size = 0  # 값이 들어 있는 칸 수

    def __len__(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        """지금 준비된 전체 칸 수입니다."""
        return len(self._slots)

    def append(self, value: Any) -> None:
        """맨 뒤에 값을 더합니다."""
        if self._size == len(self._slots):  # 빈 칸이 없으면 먼저 넓힙니다.
            self._grow()
        self._slots[self._size] = value
        self._size += 1

    def get(self, index: int) -> Any:
        """index번 값을 읽습니다."""
        self._check(index)
        return self._slots[index]

    def replace(self, index: int, value: Any) -> None:
        """index번 값을 바꿉니다."""
        self._check(index)
        self._slots[index] = value

    def pop(self) -> Any:
        """맨 뒤 값을 꺼냅니다. 칸 수는 줄이지 않습니다."""
        if self._size == 0:
            raise IndexError("빈 배열입니다.")
        self._size -= 1
        value = self._slots[self._size]
        self._slots[self._size] = None  # 꺼낸 값을 배열이 계속 붙들지 않게 비웁니다.
        return value

    # 두 배 크기의 새 배열을 만들고 값을 같은 번호에 옮긴 뒤 교체합니다.
    def _grow(self) -> None:
        new_slots: list[Any] = [None] * (len(self._slots) * 2)
        for i in range(self._size):
            new_slots[i] = self._slots[i]
        self._slots = new_slots

    # 파이썬 list와 달리 음수 번호와 아직 쓰지 않은 칸은 받지 않습니다.
    def _check(self, index: int) -> None:
        if index < 0 or index >= self._size:
            raise IndexError("범위를 벗어난 번호입니다.")
