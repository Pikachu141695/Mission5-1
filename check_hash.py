"""해시 확인: 키가 버킷 번호가 되는 과정을 한 단계씩 출력합니다."""

from hash_map import hash_key


def trace(key: str) -> None:
    """hash_key와 같은 계산을 풀어서 보여 주고, 마지막에 결과가 같은지 확인합니다."""
    print(f'키 "{key}"')
    value = 2166136261
    print(f"  시작값 {value}")
    for byte in key.encode("utf-8"):
        mixed = value ^ byte
        value = (mixed * 16777619) & 0xFFFFFFFF
        print(f"  바이트 {byte}: XOR 결과 {mixed} -> 곱한 뒤 32비트 {value}")
    print(f"  hash_key 결과 {hash_key(key)} (위 계산과 같음: {value == hash_key(key)})")
    print(f"  버킷 8개일 때 번호: {value} % 8 = {value % 8}")
    print(f"  버킷 16개일 때 번호: {value} % 16 = {value % 16}")


def compare(keys: list, bucket_counts: list) -> None:
    """바이트를 더하기만 한 값과 FNV-1a 값, 버킷 번호를 나란히 봅니다."""
    for key in keys:
        value = hash_key(key)
        places = ", ".join(f"{m}개면 {value % m}번" for m in bucket_counts)
        print(f'  "{key}": 바이트 합 {sum(key.encode("utf-8"))}, FNV-1a {value}, 버킷 {places}')


def main() -> None:
    trace("ab")
    print("글자 순서만 다른 키")
    compare(["ab", "ba"], [8, 16])
    print("대소문자만 다른 키")
    compare(["a", "A"], [8, 16, 32, 64])


if __name__ == "__main__":
    main()
