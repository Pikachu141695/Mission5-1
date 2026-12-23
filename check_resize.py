"""확장 확인: 확장 전후의 버킷 수와 로드 팩터, 모든 키가 읽히는지 봅니다."""

from hash_map import HashMap

KEYS = ["apple", "banana", "cherry", "grape", "lemon", "mango", "peach"]


def show(store: HashMap) -> None:
    print(
        f"버킷 {store.bucket_count} · 저장 {len(store)}개 · "
        f"로드 팩터 {store.load_factor:.3f}"
    )


def main() -> None:
    store = HashMap()
    # 번호를 값으로 저장해, 나중에 값까지 맞는지 확인합니다.
    for number, key in enumerate(KEYS, start=1):
        store.put(key, str(number))
        # 4개(중간), 6개(확장 직전), 7개(확장 직후)에서 출력합니다.
        if number == 4 or number == 6 or number == 7:
            show(store)

    readable = 0
    for number, key in enumerate(KEYS, start=1):
        value = store.get(key)
        print(f'GET {key} 는 "{value}" (버킷 {store.index_of(key)})')
        if value == str(number):
            readable += 1
    print(f"읽기 성공 {readable} / {len(KEYS)}")


if __name__ == "__main__":
    main()
