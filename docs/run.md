# 실행 기록

- 실행 명령: `python3 main.py` (Windows에서는 `python main.py`)
- 환경: Docker 컨테이너(Ubuntu 22.04.5, Python 3.10.12)
- 아래 화면은 가상 터미널에서 프롬프트가 뜰 때마다 한 줄씩 넣어 받은 출력 원문입니다.

## 1. 명령 6개와 오류 2종

| 확인하는 것 | 해당 입력 |
| --- | --- |
| 명령 6개(SET, GET, DEL, EXISTS, DBSIZE, KEYS) | 화면 전체 |
| 빈 저장소의 `KEYS` | 첫 번째 `KEYS` |
| 큰따옴표로 감싼 값 | `SET name "Kim Coding"` |
| 소문자 명령 | `set city Seoul` |
| 같은 키는 값만 변경 | `SET city Busan` 뒤의 `GET city`, `DBSIZE` |
| 있는 키와 없는 키의 삭제 | `DEL city` 두 번 |
| 모르는 명령 오류 | `HELLO` |
| 인자 수 오류 | `SET onlykey`, `KEYS extra` |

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

`KEYS`의 순서(`city`, `name`)는 저장한 순서가 아니라 버킷 번호 순서입니다.

### `SET city Busan` 뒤에도 `DBSIZE`가 2인 이유

저장된 키는 `name`과 `city` 두 개입니다. `city`는 앞의 `set city Seoul`에서 이미 저장했으므로 `SET city Busan`은 새 키를 만들지 않습니다. `put`이 `_find`로 `city`의 노드를 찾아 `node.value.value = value`로 값만 바꾸고 바로 돌아갑니다. 개수를 늘리는 줄(`self._size += 1`)까지 가지 않으므로 `DBSIZE`는 2 그대로이고, `GET city`의 결과만 `"Busan"`으로 바뀝니다.

## 2. 명령 이름의 대소문자와 quit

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

`sEt`, `gEt`처럼 섞어 써도 동작합니다. 키는 대소문자를 구별하므로 `color`는 `(nil)`입니다. 오류 메시지의 `HeLLo`, `sEt`, `Keys`는 입력한 그대로입니다. `QUIT`을 넣으면 프로그램이 끝납니다.

## 3. 과제 결과 예시의 입력

과제의 결과 예시에 있는 명령을 그대로 넣고 끝에 `exit`만 더했습니다.

```text
mini-redis> SET city Busan
OK
mini-redis> GET city
"Busan"
mini-redis> EXISTS town
(integer) 0
mini-redis> DBSIZE
(integer) 1
mini-redis> LOOKUP
(error) ERR unknown command 'LOOKUP'
mini-redis> SET river Nakdong
OK
mini-redis> SET port Gadeok
OK
mini-redis> KEYS
1. "river"
2. "city"
3. "port"
mini-redis> exit
```

`exit` 줄을 뺀 화면은 과제 원문의 예시와 `KEYS` 순서까지 같습니다. 과제에서 `KEYS`의 순서는 자유입니다.
