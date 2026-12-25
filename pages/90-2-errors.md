<!--
**상태**: 🔵 검토 중
**분류**: 90. 부록
**태그**: #부록 #오류
**작성일**: 2026-90-25
-->
> 📅 **최종 확인**: 2026-90-25

이 책에서 **실제로 만난 에러 메시지**를 모았습니다. 메시지는 이 책의 실행 결과에서 **그대로** 옮겼습니다(Python 3.13.18, Linux). 다른 버전에서는 문구가 다를 수 있습니다.

![에러 메시지 모음 4컷 만화](../assets/p90-2-comic-errors.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- 에러 메시지는 **마지막 줄**부터 읽습니다(07-1).
- 표의 메시지는 **이 책의 환경에서 본 그대로**입니다. 다른 환경에서의 모양은 확인하지 못했습니다(❓).
- 같은 오류 이름이라도 **원인은 다를 수** 있으니 "먼저 확인할 것"을 참고만 하세요.

[TOC]

## 1. 오류 이름 사전

| 오류 | 뜻 | 먼저 확인할 것 |
|---|---|---|
| `SyntaxError` | 문법이 틀림 | 따옴표·괄호 짝, `:` 빠짐, `=`와 `==` |
| `IndentationError` | 들여쓰기가 틀림 | `:` 다음 줄을 들여썼는지 |
| `NameError` | 없는 이름을 씀 | 철자, 대소문자, 따옴표를 빠뜨렸는지 |
| `TypeError` | 종류가 안 맞음 | 글자와 숫자를 섞지 않았는지, 인자 개수 |
| `ValueError` | 종류는 맞지만 값이 안 맞음 | `int("1,200")`처럼 바꿀 수 없는 글자 |
| `IndexError` / `KeyError` | 없는 번호 / 없는 이름표 | 번호는 0부터, 이름표 철자 |
| `FileNotFoundError` | 파일이 없음 | 경로, 실행 위치(06-4) |
| `ZeroDivisionError` | 0으로 나눔 | 나누는 값이 0인지 먼저 확인 |
| `ModuleNotFoundError` | 모듈이 없음 | 철자, 설치 여부, 가상환경(01-6) |
| `UnboundLocalError` | 함수 안 이름이 값 없이 쓰임 | 인자로 받고 `return`(05-4) |
| `JSONDecodeError` | JSON이 깨짐 | 쉼표, 따옴표, 앞뒤에 다른 글자 |
| `AssertionError` | 확인 코드 실패 | 기대값과 함수 모두 의심(07-4) |
| `KeyboardInterrupt` | 사람이 중단 | 정상 멈춤(03-3) |

![에러 이름의 갈래](../assets/p90-2-cards-errors.png)

## 2. 이 책에서 실제로 본 메시지

| 장 | 메시지 |
|---|---|
| 01 | `ModuleNotFoundError: No module named 'not_installed_module'`<br>`SyntaxError: unterminated string literal (detected at line 1)` |
| 02 | `NameError: name 'Age' is not defined. Did you mean: 'age'?`<br>`NameError: name '안녕' is not defined`<br>`SyntaxError: invalid decimal literal`<br>`TypeError: can only concatenate str (not "int") to str` |
| 03 | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`<br>`IndentationError: expected an indented block after 'for' statement on line 1`<br>`KeyboardInterrupt` |
| 04 | `IndexError: list index out of range`<br>`KeyError: '전화'`<br>`TypeError: 'tuple' object does not support item assignment` |
| 05 | `TypeError: add() missing 1 required positional argument: 'b'`<br>`NameError: name 'inner' is not defined. Did you mean: 'iter'?`<br>`UnboundLocalError: cannot access local variable 'n' where it is not associated with a value` |
| 06 | `FileNotFoundError: [Errno 2] No such file or directory: 'data/없는파일.csv'`<br>`json.decoder.JSONDecodeError: Illegal trailing comma before end of object: line 1 column 8 (char 7)`<br>`ValueError: invalid literal for int() with base 10: '1,200'` |
| 07 | `ZeroDivisionError: division by zero`<br>`AssertionError: 2+3은 5여야 합니다` |
| 08 | `IsADirectoryError: [Errno 21] Is a directory: 'data'`<br>`KeyError: '가격'` |
| 09 | `statistics.StatisticsError: mean requires at least one data point`<br>`TypeError: unsupported operand type(s) for +: 'int' and 'str'` |
| 10 | `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)` |

각 메시지가 나온 **전체 화면**은 해당 장의 `code/NN_result.txt`에 있습니다.

## 3. 오류 없이 틀리는 경우 (더 조심할 것)

| 증상 | 원인 | 쪽 |
|---|---|---|
| 합계가 마지막 값뿐 | `+=` 대신 `=` | 04-5 |
| 할인 후 가격이 음수 | 할인율 `0.1` 대신 `10` | 05-5 |
| 결과 파일에 한 파일 분량만 | 반복 안에서 `"w"`로 열기 | 06-5 |
| 8개가 7개로 | 이름이 겹쳐 덮어쓰기 | 08-1 |
| 증가율이 계산기와 다름 | 분모를 이번 달로 계산 | 09-5 |
| 다른 프로그램이 JSON을 못 읽음 | 로그가 표준 출력에 섞임 | 10-5 |

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| 내가 만난 에러 메시지를 이 표에서 찾기 | 같은 이름이면 "먼저 확인할 것"부터 |
| 표에 없는 오류를 만나면 | 마지막 줄을 복사해 공식 문서나 검색으로 찾기(개인정보 제외) |

## 👣 따라 하기

1. 오류를 만나면 이름과 마지막 줄을 먼저 확인합니다.
2. 사전의 "먼저 확인할 것"을 순서대로 시도합니다.
3. 해결하면 내가 만난 메시지를 메모해 둡니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 표에 없는 오류다 | 마지막 줄 전체를 검색하거나 AI에게 **개인정보를 가리고** 물어봅니다 |
| 고쳤는데 같은 오류다 | 줄 번호가 **내 파일**의 줄인지 확인합니다 |

## ➡️ 다음 단계로

표준 라이브러리 찾는 법은 [90-3](90-3-stdlib.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/90_*.py`, `code/90_errors_demo.sh`, `code/90_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 07-1. 에러 메시지 읽는 법
- 11-2. AI 코드 리뷰 점검표
- 90-3. 표준 라이브러리 찾아보기
