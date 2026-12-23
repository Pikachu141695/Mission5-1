# 실행 기록

아래 명령은 직접 자기 컴퓨터에서 실행하고, 화면에 나온 내용을 그대로 붙여 넣습니다.

## 입력할 명령

`python3 main.py`를 실행한 뒤 한 줄씩 입력합니다. Windows에서는 `python main.py`를 씁니다.

```text
KEYS
SET name "Kim Coding"
GET name
set city Seoul
EXISTS city
DBSIZE
KEYS
SET city Busan
GET city
DBSIZE
DEL city
DEL city
GET city
EXISTS city
HELLO
SET onlykey
KEYS extra
exit
```

| 확인하는 것 | 해당 입력 |
| --- | --- |
| 명령 6개(SET, GET, DEL, EXISTS, DBSIZE, KEYS) | 위 목록 전체 |
| 빈 저장소의 KEYS | 첫 번째 `KEYS` |
| 따옴표로 감싼 값 | `SET name "Kim Coding"` |
| 소문자 명령 | `set city Seoul` |
| 같은 키는 값만 변경 | `SET city Busan` 뒤의 `GET city`, `DBSIZE` |
| 있는 키 삭제와 없는 키 삭제 | `DEL city` 두 번 |
| 모르는 명령 오류 | `HELLO` |
| 인자 수 오류 | `SET onlykey`, `KEYS extra` |

## 실행 결과

실행 명령: `python3 main.py`

```text
```

<!-- 직접 작성: 위 결과에서 SET city Busan 뒤에 DBSIZE가 그렇게 나온 까닭은 무엇입니까? -->
