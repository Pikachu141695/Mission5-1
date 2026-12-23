# Mission 5-1 · Mini Redis

`dict` 같은 내장 자료구조를 쓰지 않고 이중 연결 리스트, 해시 맵, 최소 힙을 구현했습니다. 그 해시 맵 위에, 명령을 입력해 쓰는 키-값 저장소(Mini Redis)를 만들었습니다. 표준 라이브러리만 쓰므로 설치할 것이 없습니다.

- 저장소: <https://github.com/Pikachu141695/Mission5-1>
- 필요한 버전: Python 3.10 이상
- 문서의 출력을 얻은 환경: Docker 컨테이너(Ubuntu 22.04.5, Python 3.10.12)에서 저장소를 새 폴더에 복사해 실행했습니다. Python 3.13.18(Ubuntu 24.04.5)에서도 걸린 시간과 테스트 이름 표기를 빼면 출력이 같았습니다.

## 요구사항과 증거

| 요구사항 | 구현 위치 | 결정적인 출력 | 설명 |
| --- | --- | --- | --- |
| 이중 연결 리스트의 앞뒤 삽입·삭제 | `linked_list.py`의 `insert_front`, `insert_back`, `delete_front`, `delete_back` | `A B C`를 만들고 앞 `A`, 뒤 `C`를 빼면 `B`가 남음(`A C B`) | [목표 4](#목표-4-이중-연결-리스트의-삽입-삭제-이동) |
| 노드 제거, 맨 앞 이동, 양방향 순회가 서로 역순 | `remove`, `move_to_front`, `iter_forward`, `iter_backward` | `앞에서: D A B E` / `뒤에서: E B A D` | [확인 기록 3](docs/verification.md#3-연결-리스트와-최소-힙) |
| 자체 해시 함수, `hash()` 미사용 | `hash_map.py`의 `hash_key` | `1294271946 % 8 = 2` | [목표 1](#목표-1-해시-함수가-인덱스를-만드는-과정) |
| 체이닝. 충돌한 두 키를 조회하고, 하나를 지운 뒤 나머지를 조회 | `HashMap`의 `_find`, `put`, `delete` | `ab 는 버킷 2`, `aj 는 버킷 2`, 삭제 뒤 `GET aj 는 "2"` | [확인 기록 1](docs/verification.md#1-충돌-버킷을-넓히기-전), [목표 2](#목표-2-체이닝과-버킷-안의-구조) |
| 로드 팩터 0.75 초과 시 2배 확장(저장 뒤 판단), 확장 뒤 전부 조회 | `put`, `_resize` | `버킷 16 · 저장 7개`, `읽기 성공 7 / 7` | [확인 기록 2](docs/verification.md#2-확장), [목표 3](#목표-3-버킷을-넓히는-절차) |
| 같은 키는 값만 바꾸고 개수 유지 | `put` | `SET city Busan` 뒤에도 `DBSIZE`는 `(integer) 2` | [실행 기록 1](docs/run.md#1-명령-6개와-오류-2종) |
| 최소 힙의 삽입, 확인, 꺼내기, 개수 | `min_heap.py`의 `push`, `peek`, `pop`, `__len__` | `2 (1, 'a') 2` | [최소 힙](#최소-힙) |
| 우선순위 5개를 넣고 오름차순으로 꺼냄 | `push`, `pop` | `10 첫 번째`부터 `50 다섯 번째`까지 | [확인 기록 3](docs/verification.md#3-연결-리스트와-최소-힙) |
| 명령 6개. 데이터는 `HashMap`에만 저장 | `main.py`의 `execute` | `SET`에 `OK`, `GET`에 `"Busan"`, `KEYS`에 `1. "city"` | [목표 5](#목표-5-명령어-구현과-오류-응답) |
| `mini-redis>` 프롬프트, 대소문자 무시, `exit`·`quit` 종료 | `main.py`의 `run`, `execute` | `sEt Color Blue`에 `OK`, `QUIT`으로 종료 | [실행 기록 2](docs/run.md#2-명령-이름의-대소문자와-quit) |
| 오류 2종. 입력한 명령을 그대로 표시 | `execute`, `argument_count` | `(error) ERR unknown command 'HeLLo'` | [목표 5](#목표-5-명령어-구현과-오류-응답) |
| 큰따옴표로 감싼 값(선택 사항) | `tokenize` | `GET name`에 `"Kim Coding"` | [실행 화면](#실행-화면) |
| 저장한 키 수에 따른 조회 비용 분석 | `check_cost.py` | 키 10만 개: 8칸 고정 평균 6250.50번, 확장 평균 1.16번 | [목표 3](#목표-3-버킷을-넓히는-절차) |
| 연산별 시간 복잡도 | 확인 기록의 표 | 조회: 평균 O(1), 최악 O(n) | [시간 복잡도](docs/verification.md#시간-복잡도) |
| 해시 함수를 그렇게 설계한 이유 | `hash_map.py`의 `hash_key` | 바이트 합이 같은 `ab`, `ba`가 8칸 중 2번과 4번 | [설계 이유](docs/verification.md#해시-함수를-이렇게-설계한-이유) |
| AI의 도움을 받은 부분 한 줄 | 확인 기록 | 문서의 한 줄 | [AI](docs/verification.md#ai의-도움을-받은-부분) |
| 제약: `dict`, `set`, `collections`, `hash()` 미사용 | 모든 `.py` | `grep` 결과 0줄 | [제약 사항 확인](#제약-사항-확인) |
| Python 3.10 이상, 표준 라이브러리만 | 전체 | Python 3.10.12에서 `Ran 19 tests`, `OK` | [실행 방법](#실행-방법) |
| 보너스 4종 | `bonus/` | `레벨 순회: 10 40 20 70 50 60 30` | [보너스 과제](#보너스-과제) |

과제 목표 다섯 가지의 설명은 [목표 1](#목표-1-해시-함수가-인덱스를-만드는-과정), [목표 2](#목표-2-체이닝과-버킷-안의-구조), [목표 3](#목표-3-버킷을-넓히는-절차), [목표 4](#목표-4-이중-연결-리스트의-삽입-삭제-이동), [목표 5](#목표-5-명령어-구현과-오류-응답)에 있습니다.

## 실행 방법

저장소 폴더에서 실행합니다. Windows에서는 `python3` 대신 `python`을 씁니다.

```bash
python3 main.py              # 저장소 실행 (exit 또는 quit으로 종료)
python3 check_collision.py   # 충돌 확인
python3 check_resize.py      # 확장 확인
python3 check_structure.py   # 연결 리스트, 최소 힙 확인
python3 check_hash.py        # 해시 계산 과정
python3 check_cost.py        # 키 수에 따른 비용 측정
python3 check_bonus.py       # 보너스 4종
python3 -m unittest          # 테스트
```

`python3 -m unittest`의 결과입니다.

```text
...................
----------------------------------------------------------------------
Ran 19 tests in 0.331s

OK
```

## 실행 화면

실행 명령: `python3 main.py`. 명령 6개와 오류 2종이 모두 들어 있습니다.

```text
mini-redis> KEYS
(empty array)
mini-redis> SET name "Kim Coding"
OK
mini-redis> GET name
"Kim Coding"
mini-redis> set city Seoul
OK
mini-redis> EXISTS city
(integer) 1
mini-redis> DBSIZE
(integer) 2
mini-redis> KEYS
1. "city"
2. "name"
mini-redis> SET city Busan
OK
mini-redis> GET city
"Busan"
mini-redis> DBSIZE
(integer) 2
mini-redis> DEL city
(integer) 1
mini-redis> DEL city
(integer) 0
mini-redis> GET city
(nil)
mini-redis> EXISTS city
(integer) 0
mini-redis> HELLO
(error) ERR unknown command 'HELLO'
mini-redis> SET onlykey
(error) ERR wrong number of arguments for 'SET' command
mini-redis> KEYS extra
(error) ERR wrong number of arguments for 'KEYS' command
mini-redis> exit
```

대소문자를 섞은 입력과 과제 예시의 입력은 [실행 기록](docs/run.md)에 있습니다.

## 파일 구조

| 파일 | 내용 |
| --- | --- |
| `linked_list.py` | `LinkedList`, `Node` (이중 연결 리스트) |
| `hash_map.py` | `HashMap` (해시 함수, 체이닝, 확장) |
| `min_heap.py` | `MinHeap` (최소 힙) |
| `main.py` | 입력 반복, 명령 해석, 출력 |
| `check_collision.py`, `check_resize.py`, `check_structure.py` | 확인 기록용 스크립트 |
| `check_hash.py`, `check_cost.py` | 해시 계산 과정, 비용 측정 |
| `bonus/`, `check_bonus.py` | 보너스 과제와 확인 스크립트 |
| `tests/` | unittest |
| `docs/` | [실행 기록](docs/run.md), [확인 기록](docs/verification.md), [보너스](docs/bonus.md) |

### 파일을 나눈 이유와 한 파일로 합쳤을 때의 문제

`main.py`를 실행하면 `hash_map.py`를 부르고, `hash_map.py`는 `linked_list.py`를 부릅니다. 부르는 방향이 한쪽이라 아래쪽 파일은 위쪽 파일을 전혀 모릅니다. `min_heap.py`는 아무것도 부르지 않는 독립된 파일입니다.

```text
$ grep -nE '^(from|import) ' linked_list.py hash_map.py min_heap.py main.py
linked_list.py:3:from typing import Any, Iterator
hash_map.py:3:from linked_list import LinkedList, Node
min_heap.py:3:from typing import Any
main.py:3:import io
main.py:4:import sys
main.py:6:from hash_map import HashMap
```

나눈 기준은 "바뀌는 이유가 다르면 파일도 다르게"입니다. 해시 함수를 바꾸는 일과 오류 문구를 바꾸는 일은 서로 상관이 없습니다.

| 비교 | 지금처럼 네 파일로 나누면 | 한 파일로 합치면 |
| --- | --- | --- |
| 고칠 곳 찾기 | 충돌 처리는 `hash_map.py` 116줄, 명령 처리는 `main.py` 113줄만 봅니다. | 400줄 안에서 자료구조와 화면 출력 코드를 구별해 가며 찾아야 합니다. |
| 다시 쓰기 | [Mission 5-2](https://github.com/Pikachu141695/Mission5-2)가 자료구조 파일 3개를 한 글자도 고치지 않고 가져다 씁니다. | 자료구조만 필요해도 명령 해석과 입력 반복까지 따라옵니다. 필요한 부분을 복사하면 같은 코드가 두 벌이 되고, 오류를 고칠 때 한쪽을 빠뜨리기 쉽습니다. |
| 따로 확인하기 | `check_structure.py`는 `LinkedList`와 `MinHeap`만 불러 저장소를 켜지 않고 확인합니다. | 리스트 하나를 확인하려 해도 저장소 프로그램 전체를 불러와야 합니다. |
| 고친 영향의 범위 | `main.py`는 `put`, `get` 같은 메서드만 씁니다. 버킷 구조를 바꿔도 `main.py`는 그대로입니다. | 명령 코드가 버킷 배열을 바로 만지기 쉬워져, 구조를 바꾸면 명령 코드까지 함께 깨질 수 있습니다. |
| 나누는 비용 | 파일을 오가며 읽어야 하고 `import` 줄이 필요합니다. | 짧은 코드라면 한눈에 읽혀 더 편합니다. |

코드가 수십 줄뿐이고 다시 쓸 일이 없으면 한 파일이 낫습니다. 이 저장소는 자료구조를 다음 미션에서 다시 쓰고 하나씩 따로 확인해야 하므로 나누는 쪽을 골랐습니다. 다시 쓴 파일이 정말 같은지는 두 저장소를 나란히 내려받아 비교했습니다.

```text
$ for f in linked_list.py hash_map.py min_heap.py; do cmp Mission5-1/$f Mission5-2/$f && echo "$f 같음"; done
linked_list.py 같음
hash_map.py 같음
min_heap.py 같음
```

## 목표 1. 해시 함수가 인덱스를 만드는 과정

**뜻.** 해시 함수(hash function)는 키를 받아 정해진 계산으로 정수 하나를 만드는 함수입니다. 같은 키는 언제나 같은 정수가 됩니다. 그 정수를 버킷(키를 담는 배열의 칸) 수로 나눈 나머지가 인덱스, 즉 칸 번호입니다. 이름을 보고 사물함 번호를 정하는 규칙과 비슷합니다.

**코드에서.** `hash_map.py`의 `hash_key`가 정수를 만들고 `HashMap.index_of`가 칸 번호를 만듭니다. 방식의 이름은 FNV-1a 32비트입니다.

1. 시작값 2166136261을 둡니다.
2. 키를 UTF-8 바이트(0~255인 정수들)로 바꿉니다.
3. 바이트마다 XOR(두 비트가 다르면 1)한 뒤 16777619를 곱하고, 아래 32비트만 남깁니다(`& 0xFFFFFFFF`).
4. `index_of`가 `hash_key(key) % 버킷 수`를 칸 번호로 씁니다.

**실행 결과.** 키 `ab`의 계산을 한 단계씩 출력했습니다. 실행 명령: `python3 check_hash.py` (앞부분)

```text
키 "ab"
  시작값 2166136261
  바이트 97: XOR 결과 2166136228 -> 곱한 뒤 32비트 3826002220
  바이트 98: XOR 결과 3826002254 -> 곱한 뒤 32비트 1294271946
  hash_key 결과 1294271946 (위 계산과 같음: True)
  버킷 8개일 때 번호: 1294271946 % 8 = 2
  버킷 16개일 때 번호: 1294271946 % 16 = 10
```

저장(SET)과 조회(GET)가 같은 함수를 씁니다. 그래서 조회할 때는 전체를 뒤지지 않고 저장할 때 고른 그 칸만 봅니다.

**선택한 이유: 순서가 반영되고 짧습니다.** 바이트를 더하기만 하면 `ab`와 `ba`가 같은 값(195)이 됩니다. FNV-1a는 둘을 다른 값으로 만들고, 코드는 반복문 하나면 됩니다. 비교 출력과 자세한 설명은 [설계 이유](docs/verification.md#해시-함수를-이렇게-설계한-이유)에 있습니다.

**한계.**

- 버킷 수는 8, 16, 32처럼 2의 k제곱입니다. 이때 칸 번호는 각 바이트의 아래 k비트(이진수의 끝 k자리)로만 정해집니다. 그래서 대소문자만 다른 `a`와 `A`는 버킷 32개까지 같은 칸이고 64개에서 갈라집니다.

```text
대소문자만 다른 키
  "a": 바이트 합 97, FNV-1a 3826002220, 버킷 8개면 4번, 16개면 12번, 32개면 12번, 64개면 44번
  "A": 바이트 합 65, FNV-1a 3289118412, 버킷 8개면 4번, 16개면 12번, 32개면 12번, 64개면 12번
```

- 누구나 한 칸에 몰리는 키를 만들 수 있습니다(`check_collision.py`가 그런 키를 찾아냅니다). 실제 Redis는 그런 키를 만들기 어렵게 하는 SipHash를 씁니다.
- 계산 시간은 키 길이에 비례합니다.

**설계를 바꾸면.** 바이트 합으로 바꾸면 순서만 다른 키가 늘 충돌합니다. 합은 값도 작아서(영문 10글자면 1,300 미만) 버킷이 많아져도 앞쪽 칸만 씁니다. 나머지를 내기 전에 위쪽 비트를 아래에 섞으면(`h ^ (h >> 16)`) 위의 대소문자 같은 몰림을 줄일 수 있습니다.

## 목표 2. 체이닝과 버킷 안의 구조

**뜻.** 서로 다른 키가 같은 칸 번호가 되는 것을 충돌(collision)이라고 합니다. 키의 종류는 끝없이 많고 칸은 유한해서 피할 수 없습니다. 체이닝(chaining)은 한 칸에 여러 항목을 사슬(체인)처럼 이어 담아 해결하는 방법입니다.

**코드에서.** 버킷 배열의 각 칸은 비어 있거나(`None`), `Entry(key, value)`를 담은 `LinkedList`입니다.

- `put`: `_find`로 같은 키를 찾습니다. 있으면 값만 바꾸고, 없으면 체인 뒤에 붙입니다(`insert_back`).
- `_find`: 칸 하나를 고른 뒤 그 체인의 키를 `node.value.key == key`로 하나씩 비교합니다.
- `delete`: 찾은 노드만 체인에서 뗍니다(`chain.remove(node)`).

**실행 결과.** 실행 명령: `python3 check_collision.py`

```text
버킷 8개
ab 는 버킷 2
aj 는 버킷 2
GET ab 는 "1"
GET aj 는 "2"
DEL ab 뒤
GET ab 는 (nil)
GET aj 는 "2"
```

**선택한 이유: 버킷 안을 이중 연결 리스트로 했습니다.**

- 앞에서 만든 `LinkedList`를 그대로 씁니다.
- 찾은 노드를 앞뒤 연결만 바꿔 바로 뗍니다. 파이썬 list는 가운데를 지우면 뒤 항목을 당겨야 합니다.
- 체인이 짧아서(키 10만 개에서 평균 비교 1.16번) 트리 같은 복잡한 구조는 이득이 거의 없습니다.
- 키를 값과 함께 `Entry`에 담아, 같은 칸의 키를 구별합니다.

다른 방법도 있습니다. 균형 트리는 체인이 아주 길 때 O(log n)이지만 구현이 큽니다. 개방 주소법(다른 빈 칸에 넣기)은 지운 자리를 따로 표시해야 하고, 과제는 체이닝을 지정합니다.

**한계.** 모든 키가 한 칸에 몰리면 체인 길이가 n이 되어 조회가 O(n)입니다(n은 키 수). 항목마다 노드 객체가 하나씩 필요해 메모리도 듭니다.

**설계를 바꾸면.** 체인을 단방향 리스트로 바꾸면 지울 때 앞 노드를 기억하며 찾아야 합니다. 파이썬 list로 바꾸면 이 과제의 제약상 끝에서만 뺄 수 있어, 마지막 항목을 빈자리로 옮기는 방식으로 지워야 합니다.

## 목표 3. 버킷을 넓히는 절차

**뜻.** 로드 팩터(load factor)는 저장한 키 수를 버킷 수로 나눈 값입니다. 칸 하나에 평균 몇 개가 들었는지를 뜻합니다. 이 값이 0.75를 넘으면 버킷 배열을 두 배로 새로 만들고 모든 키를 다시 배치합니다.

**코드에서.**

1. `put`이 새 키를 먼저 저장하고 개수를 늘립니다.
2. 로드 팩터가 0.75를 **초과**하는지 확인합니다.
3. `_resize`가 `[None] * 새 크기`로 새 배열을 만듭니다.
4. 기존 배열을 0번 칸부터 번호로 돌며 모든 `Entry`를 꺼내, 새 버킷 수로 번호를 다시 계산해 넣습니다.
5. 모두 옮긴 뒤 배열을 교체합니다.

**값을 잃지 않는 이유.**

- 기존 배열과 체인은 읽기만 합니다.
- 모든 칸의 모든 항목을 한 번씩 거칩니다.
- 키와 값을 묶은 `Entry`를 통째로 옮깁니다.
- 다 옮긴 뒤에야 교체합니다.
- 옮길 때와 나중에 조회할 때 번호를 같은 식(`hash_key(key) % 버킷 수`)으로 계산합니다.

**실행 결과.** 실행 명령: `python3 check_resize.py`

```text
버킷 8 · 저장 4개 · 로드 팩터 0.500
버킷 8 · 저장 6개 · 로드 팩터 0.750
버킷 16 · 저장 7개 · 로드 팩터 0.438
GET apple 는 "1" (버킷 15)
GET banana 는 "2" (버킷 0)
GET cherry 는 "3" (버킷 8)
GET grape 는 "4" (버킷 0)
GET lemon 는 "5" (버킷 0)
GET mango 는 "6" (버킷 5)
GET peach 는 "7" (버킷 6)
읽기 성공 7 / 7
```

6개는 6 ÷ 8 = 0.750으로 0.75를 넘지 않습니다. 7번째를 저장하면 7 ÷ 8 = 0.875가 되어 16개로 넓힙니다. 그 뒤 로드 팩터는 7 ÷ 16 = 0.4375(표시 0.438)입니다.

**선택한 이유: 버킷 수를 그대로 두면 조회가 느려지기 때문입니다.** 칸 수가 고정이면 키가 늘수록 체인이 길어집니다. 아래는 있는 키를 조회할 때 필요한 키 비교 횟수입니다. 실행 명령: `python3 check_cost.py` (앞부분)

```text
[1] 있는 키를 조회할 때의 키 비교 횟수
  키 10개 | 버킷 8개 고정: 평균 1.20번, 최대 2번 | 확장(버킷 16개): 평균 1.00번, 최대 1번
  키 100개 | 버킷 8개 고정: 평균 6.76번, 최대 13번 | 확장(버킷 256개): 평균 1.12번, 최대 2번
  키 1000개 | 버킷 8개 고정: 평균 63.00번, 최대 126번 | 확장(버킷 2048개): 평균 1.27번, 최대 4번
  키 10000개 | 버킷 8개 고정: 평균 625.50번, 최대 1251번 | 확장(버킷 16384개): 평균 1.33번, 최대 4번
  키 100000개 | 버킷 8개 고정: 평균 6250.50번, 최대 12502번 | 확장(버킷 262144개): 평균 1.16번, 최대 5번
```

8개로 고정하면 키가 10배가 될 때 비교 횟수도 약 10배가 됩니다. 조회가 O(n)이 되는 것입니다. 넓히면 10만 개에서도 평균 1번 남짓이라 평균 O(1)입니다.

두 배씩 넓히면 넓히는 일이 점점 드물어집니다. 아래 측정에서 10만 개를 저장하는 동안 다시 배치한 키는 저장 1번당 평균 1.97개였습니다. 기준 0.75는 빈 칸(메모리 낭비)과 체인 길이 사이의 절충이며, 과제가 정한 값입니다.

**한계: 넓히는 순간의 저장은 느립니다.** 같은 스크립트의 마지막 부분입니다. 시간 값은 실행할 때마다 다릅니다.

```text
  12289번째 저장: 버킷 16384 -> 32768, 키 12289개 재배치, 24.095밀리초
  24577번째 저장: 버킷 32768 -> 65536, 키 24577개 재배치, 71.376밀리초
  49153번째 저장: 버킷 65536 -> 131072, 키 49153개 재배치, 190.162밀리초
  98305번째 저장: 버킷 131072 -> 262144, 키 98305개 재배치, 458.801밀리초
  확장 15번, 재배치한 키 합계 196617개 (저장 1번당 1.97개)
  확장이 없는 저장의 중앙값: 0.003밀리초
```

보통의 저장은 0.003밀리초인데, 98305번째 저장은 키 98305개를 모두 옮기느라 458.801밀리초가 걸렸습니다. 저장 공간이 부족해질 때 잠시 느려지는 이유입니다. 실제 Redis는 조금씩 나눠 옮깁니다(점진적 rehash). 또 이 구현은 키를 지워도 버킷 수를 줄이지 않습니다.

**설계를 바꾸면.** 기준을 올리면(예: 2.0) 확장은 줄고 체인은 길어집니다. 낮추면 반대로 메모리를 더 씁니다. 두 배가 아니라 8칸씩만 늘리면 키 몇 개마다 전체를 다시 옮겨야 해서, 옮기는 총량이 키 수의 제곱에 비례합니다.

## 목표 4. 이중 연결 리스트의 삽입, 삭제, 이동

**뜻.** 노드(node)는 값 하나와 앞 노드(`prev`), 뒤 노드(`next`)를 가리키는 칸입니다. 리스트는 맨 앞(`head`)과 맨 뒤(`tail`)를 기억합니다. 앞뒤가 고리로 이어진 기차 칸과 비슷합니다.

**한 번에 끝나는 이유.** 대상 노드를 알고 있으면, 고칠 곳은 그 노드의 앞뒤와 `head`, `tail`뿐입니다. 리스트가 10개든 100만 개든 고치는 연결 수가 같으므로 O(1)입니다. 실제로 `remove`, `_link_front`, `_link_back`에는 반복문이 없습니다.

| 연산 | 메서드 | 고치는 것 |
| --- | --- | --- |
| 앞에 삽입 | `insert_front` | 새 노드의 `next`, 옛 앞 노드의 `prev`, `head` |
| 뒤에 삽입 | `insert_back` | 새 노드의 `prev`, 옛 뒤 노드의 `next`, `tail` |
| 특정 노드 삭제 | `remove` | 앞 노드의 `next`, 뒤 노드의 `prev` (끝이면 `head`, `tail`) |
| 앞·뒤에서 삭제 | `delete_front`, `delete_back` | `head`, `tail` 노드에 `remove` |
| 맨 앞으로 이동 | `move_to_front` | 떼어 낸 뒤 같은 노드를 맨 앞에 다시 연결 |

빈 리스트에 넣으면 그 노드가 `head`이자 `tail`이 됩니다.

**실행 결과.** 실행 명령: `python3 check_structure.py` (연결 리스트 부분)

```text
처음
  앞에서: A B C D E
  뒤에서: E D C B A
가운데 C 삭제
  앞에서: A B D E
  뒤에서: E D B A
D를 맨 앞으로 이동
  앞에서: D A B E
  뒤에서: E B A D
```

삭제와 이동 뒤에도 앞에서 본 결과와 뒤에서 본 결과가 서로 정확히 거꾸로입니다. 앞뒤 삽입과 삭제는 아래 한 줄로 확인합니다.

```bash
python3 -c 'from linked_list import LinkedList; a = LinkedList(); a.insert_back("B"); a.insert_front("A"); a.insert_back("C"); print(*a.iter_forward()); print(a.delete_front(), a.delete_back(), *a.iter_forward())'
```

```text
A B C
A C B
```

둘째 줄은 앞에서 꺼낸 `A`, 뒤에서 꺼낸 `C`, 남은 `B`입니다.

**선택한 이유: 단방향이 아니라 이중 연결 리스트.** 가운데 C를 지우려면 앞 노드 B의 `next`를 D로 바꿔야 합니다. 단방향 리스트의 C는 B를 모르므로 `head`부터 걸어가 B를 찾아야 해서 O(n)입니다. 이중 연결 리스트는 `C.prev`가 바로 B라서, `B.next = D`와 `D.prev = B`로 끝납니다. 대신 노드마다 참조가 하나 더 있고, 고칠 연결도 늘어납니다.

**한계.**

- "노드를 알고 있다"가 전제입니다. 값만 알면 찾는 데 O(n)이 듭니다. 그래서 `insert_front`, `insert_back`은 만든 노드를 돌려줍니다.
- 몇 번째 값을 바로 꺼낼 수 없습니다.
- 노드의 `owner`는 그 노드가 든 리스트입니다. 이미 지운 노드나 다른 리스트의 노드를 넘기면 `ValueError`가 납니다. 막지 않으면 `head`, `tail`, 개수가 조용히 어긋납니다.

**설계를 바꾸면.** `tail`을 기억하지 않으면 뒤에 삽입할 때마다 끝까지 걸어가야 합니다. 파이썬 list로 만들면 맨 앞에 넣을 때 모든 항목을 한 칸씩 밀어야 합니다.

## 목표 5. 명령어 구현과 오류 응답

**뜻.** 프로그램은 한 줄 읽기, 해석, 실행, 출력을 반복합니다. 이런 반복을 REPL이라고 합니다.

**코드에서.** `main.py`의 흐름입니다.

1. `run`이 `mini-redis> ` 프롬프트로 한 줄을 받고, `tokenize`가 공백으로 나눕니다. 큰따옴표 안의 공백은 그대로 둡니다.
2. `execute`는 첫 조각을 명령 이름 `name`으로 보고, `name.lower()`로 비교해 대소문자를 무시합니다.
3. `argument_count`가 `None`이면 모르는 명령 오류, 인자 수가 다르면 개수 오류를 냅니다.
4. 검사를 통과하면 `HashMap`의 메서드를 부르고 정해진 형식의 문자열을 만듭니다.

| 명령 | 부르는 것 | 출력 |
| --- | --- | --- |
| `SET key value` | `put` | `OK` |
| `GET key` | `get` | `"value"` 또는 `(nil)` |
| `DEL key` | `delete` | `(integer) 1` 또는 `(integer) 0` |
| `EXISTS key` | `contains` | `(integer) 1` 또는 `(integer) 0` |
| `DBSIZE` | `len(store)` | `(integer) N` |
| `KEYS` | `keys`, `format_keys` | `1. "key"` 목록 또는 `(empty array)` |
| `exit`, `quit` | `run`이 종료 | 없음 (Ctrl-C, EOF로도 끝납니다) |

오류 형식은 두 가지뿐입니다.

- `(error) ERR unknown command '<cmd>'`
- `(error) ERR wrong number of arguments for '<cmd>' command`

**실행 결과.** `python3 main.py`에 대소문자를 섞어 넣었습니다.

```text
mini-redis> sEt Color Blue
OK
mini-redis> gEt Color
"Blue"
mini-redis> GET color
(nil)
mini-redis> HeLLo
(error) ERR unknown command 'HeLLo'
mini-redis> sEt onlykey
(error) ERR wrong number of arguments for 'sEt' command
mini-redis> Keys extra
(error) ERR wrong number of arguments for 'Keys' command
mini-redis> QUIT
```

명령 이름은 섞어 써도 동작하고, 오류 메시지에는 입력한 그대로 나옵니다. 키는 대소문자를 구별해서 `color`는 `(nil)`입니다.

**선택한 이유: 실행 전에 한곳에서 검사합니다.** 이름과 인자 수를 먼저 확인하면 각 명령은 맞는 인자만 받으므로, 인자가 모자라 프로그램이 멈추지 않습니다. 오류 메시지는 소문자로 바꾸기 전의 `name`을 씁니다. 명령 표를 `dict`로 만드는 방법은 제약상 쓸 수 없어 `match`를 썼습니다.

**한계.** 따옴표 안에 따옴표를 넣는 `\"` 표기는 지원하지 않고, 짝 없는 따옴표는 일반 글자로 봅니다. `KEYS`는 패턴 검색이 없고 저장한 순서를 지키지 않습니다. 값은 문자열만 저장하며, 프로그램을 끝내면 사라집니다.

**설계를 바꾸면.** 명령을 하나 늘릴 때는 `argument_count`에 이름을, `execute`에 `case`를 더합니다. 저장 구조를 바꿔도 `put`, `get`, `delete`, `contains`, `keys`, 길이만 같으면 `main.py`는 그대로입니다.

## 최소 힙

**뜻.** 최소 힙(min heap)은 `(우선순위, 값)` 쌍 가운데 우선순위가 가장 작은 것이 늘 맨 앞에 오는 구조입니다. 완전 이진 트리(위층부터, 왼쪽부터 빈틈없이 채운 트리)를 배열 하나로 표현합니다. `i`번의 부모는 `(i-1)//2`번, 자식은 `2i+1`, `2i+2`번이고, 부모의 우선순위는 자식보다 크지 않습니다.

**코드에서.** `min_heap.py`의 `MinHeap`입니다.

- `push`: 맨 뒤에 넣고, 부모보다 작으면 자리를 바꾸며 올립니다(`_sift_up`). O(log n)
- `peek`: 0번 칸을 돌려줍니다. O(1)
- `pop`: 0번 칸을 꺼내고 맨 뒤 항목을 0번에 놓은 뒤, 더 작은 자식과 바꾸며 내립니다(`_sift_down`). O(log n)
- `len(heap)`: 저장한 개수. O(1)

**실행 결과.** 실행 명령: `python3 check_structure.py` (힙 부분)

```text
힙에 넣은 순서: 30 10 50 20 40
꺼낸 순서:
  10 첫 번째
  20 두 번째
  30 세 번째
  40 네 번째
  50 다섯 번째
```

`peek`은 꺼내지 않고 보기만 합니다. 아래 출력은 차례로 개수, 가장 작은 항목, 다시 센 개수입니다.

```bash
python3 -c 'from min_heap import MinHeap; h = MinHeap(); h.push(5, "e"); h.push(1, "a"); print(len(h), h.peek(), len(h))'
```

```text
2 (1, 'a') 2
```

**선택한 이유: 전체를 정렬해 두지 않고 힙을 씁니다.** 필요한 것은 가장 작은 하나입니다. 정렬된 배열은 새 항목의 자리를 비우려고 뒤 항목들을 밀어야 해서 넣기가 O(n)입니다. 힙은 맨 위에서 맨 아래까지 한 갈래만 고치므로 넣기와 꺼내기가 O(log n)입니다. 100만 개라도 높이가 20층 정도라 자리 바꿈이 20번 안팎이면 됩니다. 반대로 정렬하지 않은 배열은 넣기는 빠르지만 꺼낼 때마다 전부 뒤져야 합니다.

**한계.** 우선순위가 같은 항목이 넣은 순서대로 나온다고 보장하지 않습니다. 가장 작은 것이 아닌 항목을 찾는 일은 O(n)입니다. 빈 힙에서 `peek`, `pop`을 하면 `IndexError`가 납니다. Mini Redis의 명령은 힙을 쓰지 않습니다.

**설계를 바꾸면.** 비교 방향을 뒤집으면 가장 큰 것이 먼저 나오는 최대 힙이 됩니다.

## 제약 사항 확인

- `dict`, `set`, `collections`, `hash()`를 쓰지 않습니다. 테스트 코드도 같습니다. 저장소 폴더에서 아래 명령을 실행하면 한 줄도 나오지 않습니다(grep 종료 코드 1).

```bash
grep -rnE "\b(dict|set|frozenset|hash)\(|\{\}|collections|heapq" --include="*.py" .
```

- 해시 맵의 버킷 배열은 번호로 읽고 쓰기, 길이 확인(`len`), 새 배열로 교체만 합니다.
- 키를 찾을 때 `in`, `index`, `count`를 쓰지 않고 `_find`에서 하나씩 비교합니다.
- 가져오는 외부 모듈 가운데 자료구조를 제공하는 것은 없습니다. `linked_list.py`와 `min_heap.py`의 `typing`은 타입 표시용입니다.

## 보너스 과제

네 항목을 모두 구현했습니다. 실행 명령은 `python3 check_bonus.py`이고, 조사 내용과 설명은 [docs/bonus.md](docs/bonus.md)에 있습니다.

| 항목 | 파일 | 확인 출력 |
| --- | --- | --- |
| [동적 배열](docs/bonus.md#1-동적-배열) | `bonus/dynamic_array.py` | `50 추가: 저장 5개, 칸 8개` |
| [스택·큐·덱 비교와 덱](docs/bonus.md#2-스택-큐-덱) | `bonus/deque.py` (`LinkedList` 사용) | `스택처럼 (뒤에 넣고 뒤에서 꺼냄): C B A` |
| [이진 트리와 순회 4종](docs/bonus.md#3-이진-트리와-순회) | `bonus/binary_tree.py` | `레벨 순회: 10 40 20 70 50 60 30` |
| [이진 탐색 트리](docs/bonus.md#4-이진-탐색-트리) | `bonus/bst.py` | `중위 순회: 20 30 40 50 60 70 80` |
