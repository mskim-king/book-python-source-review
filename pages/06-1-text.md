<!--
**상태**: 🔵 검토 중
**분류**: 06. 파일과 데이터
**태그**: #파일
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

메모, 로그, 보고서 초안처럼 **글자로 된 파일**을 파이썬으로 만들고 읽어 봅니다. 파일을 다룰 때 가장 중요한 것은 **덮어쓰기를 조심하는 것**입니다.

![텍스트 파일 읽고 쓰기 4컷 만화](../assets/p06-1-comic-text.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- `with open(경로, 모드, encoding="utf-8") as f:`로 열면 블록이 끝날 때 **자동으로 닫힙니다**.
- 모드 `"r"`는 읽기, `"w"`는 **새로 쓰기(기존 내용 삭제)**, `"a"`는 **끝에 덧붙이기**입니다.
- `f.read()`는 통째로, `for line in f:`는 한 줄씩 읽습니다.

[TOC]

## 1. 코드 읽기

`code/06_text.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 실행했습니다. 연습 결과 파일은 모두 `practice_out` 폴더에만 만들어집니다.

```python
# 텍스트 파일 읽고 쓰기 (연습용 폴더 practice_out 에만 만듭니다)
from pathlib import Path

out = Path("practice_out")
out.mkdir(exist_ok=True)
memo = out / "memo.txt"

with open(memo, "w", encoding="utf-8") as f:
    f.write("첫째 줄\n")
    f.write("둘째 줄\n")

with open(memo, "a", encoding="utf-8") as f:
    f.write("셋째 줄(덧붙임)\n")

with open(memo, "r", encoding="utf-8") as f:
    text = f.read()
print(repr(text))

with open(memo, "r", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 5~6 | `out.mkdir(exist_ok=True)` | 연습용 폴더를 만듭니다. 이미 있어도 오류 없이 넘어갑니다 |
| 9 | `open(memo, "w", ...)` | **`w`는 쓰기**: 파일이 없으면 만들고, **있으면 내용을 비우고** 새로 씁니다 |
| 9 | `encoding="utf-8"` | 글자 저장 방식을 **명시**합니다(한글이 깨지지 않게) |
| 10~11 | `f.write("첫째 줄\n")` | 글자를 씁니다. `\n`은 **줄 바꿈**입니다 |
| 14 | `open(memo, "a", ...)` | **`a`는 덧붙이기**: 기존 내용 뒤에 이어 씁니다 |
| 18~19 | `f.read()` | 파일 전체를 글자 하나로 읽습니다 |
| 22~23 | `for number, line in enumerate(f, start=1)` | **한 줄씩** 읽으며 번호를 붙입니다(03-2) |
| 23 | `line.strip()` | 줄 끝의 줄 바꿈을 지웁니다 |

![파일 모드 세 가지](../assets/p06-1-cards-text.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python 06_text.py
'첫째 줄\n둘째 줄\n셋째 줄(덧붙임)\n'
1 첫째 줄
2 둘째 줄
3 셋째 줄(덧붙임)
```

첫 줄의 `repr(text)`는 줄 바꿈(`\n`)까지 **그대로** 보여 줍니다. `w`로 두 줄을 쓰고 `a`로 한 줄을 덧붙였으므로 세 줄이 남았습니다.

[[TIP("⚠️ w 모드는 기존 파일을 비웁니다")]]
`"w"`로 이미 있는 파일을 열면 **내용이 즉시 사라집니다.** 이 책의 예제는 연습용 `practice_out` 폴더에만 씁니다. **업무 파일이나 원본에 `"w"`를 쓰기 전에는 반드시 복사본으로 연습**하고, 새 이름의 파일로 저장하세요.
[[/TIP]]

## 3. 자주 나는 오류

▶️ 실행함

```text
--- ① 없는 파일을 읽음
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    open("data/없는파일.csv", encoding="utf-8")
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'data/없는파일.csv'
```

`FileNotFoundError`는 **그 경로에 파일이 없다**는 뜻입니다. 철자, 폴더, 그리고 **파이썬을 실행한 위치**를 확인합니다(06-4).

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| 덧붙이기 블록을 한 번 더 두고 실행하면 | 셋째 줄이 두 번 쌓일 것(첫 `w`가 먼저 파일을 비웁니다. 짐작해 확인) |
| `"a"`를 `"w"`로 바꾸면 | 셋째 줄만 남을 것 |
| `encoding="utf-8"`을 지우면 | 환경에 따라 한글이 깨질 수 있음(이 책은 Linux에서만 확인) |

## 👣 따라 하기

1. `w`와 `a`의 차이를 내 말로 설명합니다.
2. 실행해 세 줄이 남는지 확인합니다.
3. 연습 폴더의 `memo.txt`를 열어 내용을 눈으로 확인합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `FileNotFoundError`가 난다 | 경로와 실행 위치를 확인합니다(06-4) |
| 한글이 깨져 보인다 | `encoding="utf-8"`을 쓰고, 파일을 여는 편집기의 인코딩도 확인합니다(❓ 환경별 설정은 확인하지 못함) |

## ➡️ 다음 단계로

표 모양 파일은 [06-2](06-2-csv.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_*.py`, `code/06_errors_demo.sh`, `code/06_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 03-2. for
- 06-2. CSV 읽고 쓰기
- 06-4. 경로와 폴더: pathlib
