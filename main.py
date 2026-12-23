"""Mini Redis: 터미널에서 명령을 입력하는 키-값 저장소입니다."""

import io
import sys

from hash_map import HashMap

PROMPT = "mini-redis> "


def tokenize(line: str) -> list[str]:
    """공백으로 나눕니다. 큰따옴표로 감싼 부분은 공백이 있어도 한 덩어리입니다."""
    tokens: list[str] = []
    i = 0
    while i < len(line):
        if line[i].isspace():
            i += 1
            continue
        if line[i] == '"':
            end = _closing_quote(line, i + 1)
            if end != -1:
                tokens.append(line[i + 1 : end])  # 따옴표는 빼고 담습니다.
                i = end + 1
                continue
        # 따옴표가 아니거나 짝이 없으면 다음 공백까지를 그대로 읽습니다.
        start = i
        while i < len(line) and not line[i].isspace():
            i += 1
        tokens.append(line[start:i])
    return tokens


def _closing_quote(line: str, start: int) -> int:
    """뒤에 공백이나 줄 끝이 오는 첫 큰따옴표의 위치입니다. 없으면 -1입니다."""
    for i in range(start, len(line)):
        if line[i] == '"' and (i + 1 == len(line) or line[i + 1].isspace()):
            return i
    return -1


def argument_count(command: str) -> int | None:
    """명령에 필요한 인자 수입니다. 모르는 명령이면 None입니다."""
    match command:
        case "set":
            return 2
        case "get" | "del" | "exists":
            return 1
        case "dbsize" | "keys" | "exit" | "quit":
            return 0
        case _:
            return None


def execute(store: HashMap, tokens: list[str]) -> str:
    """명령 하나를 처리하고 출력할 문자열을 돌려줍니다."""
    name, args = tokens[0], tokens[1:]
    command = name.lower()  # 대소문자를 구분하지 않습니다.

    # 오류 메시지에는 사용자가 입력한 그대로(name)를 씁니다.
    expected = argument_count(command)
    if expected is None:
        return f"(error) ERR unknown command '{name}'"
    if len(args) != expected:
        return f"(error) ERR wrong number of arguments for '{name}' command"

    match command:
        case "set":
            store.put(args[0], args[1])
            return "OK"
        case "get":
            value = store.get(args[0])
            return "(nil)" if value is None else f'"{value}"'
        case "del":
            return f"(integer) {int(store.delete(args[0]))}"
        case "exists":
            return f"(integer) {int(store.contains(args[0]))}"
        case "dbsize":
            return f"(integer) {len(store)}"
        case _:  # 남은 명령은 keys입니다. exit, quit은 run에서 처리합니다.
            return format_keys(store.keys())


def format_keys(keys: list[str]) -> str:
    if len(keys) == 0:
        return "(empty array)"
    lines: list[str] = []
    for number, key in enumerate(keys, start=1):
        lines.append(f'{number}. "{key}"')
    return "\n".join(lines)


def run() -> None:
    """입력을 한 줄씩 받아 처리하는 반복(REPL)입니다."""
    store = HashMap()
    while True:
        try:
            tokens = tokenize(input(PROMPT))
            if len(tokens) == 0:  # 빈 줄은 넘어갑니다.
                continue
            command = tokens[0].lower()
            if len(tokens) == 1 and (command == "exit" or command == "quit"):
                return
            print(execute(store, tokens))
        except (EOFError, KeyboardInterrupt):  # Ctrl-D(Windows는 Ctrl-Z), Ctrl-C
            print()
            return


if __name__ == "__main__":
    # UTF-8로 읽을 수 없는 입력이 들어와도 멈추지 않게 합니다.
    if isinstance(sys.stdin, io.TextIOWrapper):
        sys.stdin.reconfigure(errors="replace")
    run()
