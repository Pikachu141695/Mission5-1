"""비용 확인: 키가 늘 때 조회의 비교 횟수와, 확장이 일어난 저장의 비용을 봅니다."""

import time

from hash_map import HashMap, hash_key

CHECKPOINTS = [10, 100, 1000, 10000, 100000]


def comparisons(count: int, bucket_count: int) -> tuple[float, int]:
    """key0부터 count개를 나눠 담았을 때, 있는 키를 찾는 평균·최대 비교 횟수입니다.

    HashMap은 hash_key(key) % 버킷 수 칸에 넣으므로 체인 길이를 같은 식으로 셀 수 있습니다.
    길이 L인 체인의 키들은 1번째부터 L번째에서 찾으므로 비교 횟수의 합은 L(L+1)/2입니다.
    """
    lengths = [0] * bucket_count
    for i in range(count):
        lengths[hash_key(f"key{i}") % bucket_count] += 1
    total = 0
    for length in lengths:
        total += length * (length + 1) // 2
    return total / count, max(lengths)


def main() -> None:
    store = HashMap()
    lookup_lines: list = []
    resize_lines: list = []
    normal_times: list = []
    moved = 0

    for number in range(1, CHECKPOINTS[-1] + 1):
        key = f"key{number - 1}"
        before = store.bucket_count
        start = time.perf_counter()
        store.put(key, "v")
        seconds = time.perf_counter() - start

        if store.bucket_count == before:
            normal_times.append(seconds)
        else:  # 이 저장에서 확장이 일어났고, 그때까지의 키를 모두 다시 배치했습니다.
            moved += len(store)
            resize_lines.append(
                f"  {number}번째 저장: 버킷 {before} -> {store.bucket_count}, "
                f"키 {len(store)}개 재배치, {seconds * 1000:.3f}밀리초"
            )

        for checkpoint in CHECKPOINTS:
            if number == checkpoint:
                fixed_average, fixed_longest = comparisons(number, 8)
                average, longest = comparisons(number, store.bucket_count)
                lookup_lines.append(
                    f"  키 {number}개 | 버킷 8개 고정: 평균 {fixed_average:.2f}번, 최대 {fixed_longest}번"
                    f" | 확장(버킷 {store.bucket_count}개): 평균 {average:.2f}번, 최대 {longest}번"
                )

    print("[1] 있는 키를 조회할 때의 키 비교 횟수")
    print("\n".join(lookup_lines))
    print(f"[2] 키 {len(store)}개를 저장하는 동안 확장이 일어난 저장")
    print("\n".join(resize_lines))
    print(
        f"  확장 {len(resize_lines)}번, 재배치한 키 합계 {moved}개"
        f" (저장 1번당 {moved / len(store):.2f}개)"
    )
    normal_times.sort()
    median = normal_times[len(normal_times) // 2]
    print(f"  확장이 없는 저장의 중앙값: {median * 1000:.3f}밀리초")


if __name__ == "__main__":
    main()
