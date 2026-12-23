"""충돌 확인: 같은 버킷에 들어간 두 키를 각각 읽고, 하나를 지워도 다른 하나가 남는지 봅니다."""

from hash_map import HashMap

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def find_colliding_key(store: HashMap, first: str) -> str:
    """first와 버킷 번호가 같은 두 글자 키를 찾습니다."""
    target = store.index_of(first)
    for a in LETTERS:
        for b in LETTERS:
            key = a + b
            if key != first and store.index_of(key) == target:
                return key
    raise RuntimeError("충돌하는 키를 찾지 못했습니다.")


def main() -> None:
    store = HashMap()
    first = "ab"
    second = find_colliding_key(store, first)

    # 두 개만 저장하므로 확장은 일어나지 않습니다.
    store.put(first, "1")
    store.put(second, "2")
    print(f"버킷 {store.bucket_count}개")
    print(f"{first} 는 버킷 {store.index_of(first)}")
    print(f"{second} 는 버킷 {store.index_of(second)}")
    print(f'GET {first} 는 "{store.get(first)}"')
    print(f'GET {second} 는 "{store.get(second)}"')

    # 체인에서 하나만 지웁니다.
    store.delete(first)
    print(f"DEL {first} 뒤")
    print(f"GET {first} 는 {store.get(first) or '(nil)'}")
    print(f'GET {second} 는 "{store.get(second)}"')


if __name__ == "__main__":
    main()
