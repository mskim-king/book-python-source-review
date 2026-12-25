<!--
**상태**: 🔵 검토 중
**분류**: 08. 소스 리뷰 실습 ①
**태그**: #자동화 #소스리뷰
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

이름이 제각각인 파일(`Report 최종 (1).txt`, `메모 .txt`)을 **규칙에 맞게 정리**하는 코드를 읽습니다. 핵심은 **미리 보기 → 이름 겹침 확인 → 복사** 순서입니다.

![파일 이름 일괄 정리 4컷 만화](../assets/p08-1-comic-rename.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- 이름을 바꾸는 규칙을 함수 하나(`clean`)로 만들고, **먼저 표로 보여 줍니다.**
- 정리한 이름이 **서로 겹치면** 파일이 사라질 수 있으므로 **겹침을 먼저 검사**합니다.
- `--apply`를 붙여야만 **새 폴더에 복사**합니다. 원본 이름은 바꾸지 않습니다.

[TOC]

> 🛡️ **이 장의 약속**: 원본은 **지우지도 바꾸지도 않고**, 먼저 **미리 보기**를 보고, 결과는 **새 폴더에 복사**합니다. 업무 파일이나 회사 공용 폴더에서는 그대로 실행하지 마세요.

[[TIP("🧪 연습용 가짜 파일을 만드는 도우미")]]
이 장의 예제는 `code/sandbox.py`가 `practice_out/inbox`에 **연습용 가짜 파일 8개**(`Report 최종 (1).txt`, `photo 01.png` 등. 내용은 한 줄)를 만든 뒤 시작합니다. 내 컴퓨터의 진짜 파일은 건드리지 않습니다. `practice_out` 폴더는 연습이 끝나면 직접 지워도 됩니다.
[[/TIP]]

## 1. 코드 읽기

`code/08_rename.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 `python 파일이름.py`로 실행했습니다. 연습용 가짜 파일은 `practice_out` 폴더에만 만들어집니다.

```python
# 파일 이름 일괄 정리: 먼저 미리 보기, --apply 를 붙이면 새 폴더에 "복사"합니다
import shutil
import sys
from pathlib import Path

from sandbox import make_inbox


def clean(name):
    path = Path(name)
    stem = path.stem.replace("(", "").replace(")", "").strip()
    stem = stem.replace(" ", "_").lower()
    return stem + path.suffix.lower()


inbox = make_inbox()
out = Path("practice_out") / "renamed"
plan = {}
for src in sorted(inbox.iterdir()):
    plan[src] = out / clean(src.name)

names = [dst.name for dst in plan.values()]
if len(names) != len(set(names)):
    print("이름이 겹칩니다. 중단합니다.")
    sys.exit(1)

apply = "--apply" in sys.argv
for src, dst in plan.items():
    print(("복사" if apply else "미리보기"), src.name, "→", dst.name)

if apply:
    out.mkdir(parents=True, exist_ok=True)
    for src, dst in plan.items():
        shutil.copy2(src, dst)
    print("완료:", len(list(out.iterdir())), "개 (원본", len(plan), "개는 그대로)")
else:
    print("실제로는 아무것도 바꾸지 않았습니다. 적용하려면 --apply")
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 9~13 | `def clean(name):` | 이름 규칙: 괄호 제거 → 앞뒤 공백 제거 → 공백을 `_`로 → 소문자로. 확장자도 소문자로 |
| 16 | `make_inbox()` | 연습용 가짜 파일을 만들고 그 폴더를 돌려줍니다 |
| 18~20 | `plan[src] = out / clean(src.name)` | **원본 → 새 경로** 짝을 딕셔너리에 모아 둡니다(실제 변경 아님) |
| 22~25 | `len(names) != len(set(names))` | 새 이름에 **중복이 있으면**(집합으로 세면 줄어듦, 04-3) 중단합니다 |
| 27 | `"--apply" in sys.argv` | 실행할 때 붙인 **옵션**을 확인합니다. 없으면 미리 보기만 합니다 |
| 31~35 | `if apply:` 안의 `shutil.copy2(src, dst)` | **복사**합니다(원본 유지, 수정 시간 정보도 함께 복사) |

![미리 보기 후 복사](../assets/p08-1-flow-rename.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`) — ① 미리 보기

```text
$ python 08_rename.py
미리보기 Report 최종 (1).txt → report_최종_1.txt
미리보기 Report 최종.txt → report_최종.txt
미리보기 notes.md → notes.md
미리보기 photo 01.png → photo_01.png
미리보기 photo 02.png → photo_02.png
미리보기 report FINAL.txt → report_final.txt
미리보기 sales Jan.csv → sales_jan.csv
미리보기 메모 .txt → 메모.txt
실제로는 아무것도 바꾸지 않았습니다. 적용하려면 --apply
```

▶️ 실행함 — ② 적용(복사)

```text
$ python 08_rename.py --apply
복사 Report 최종 (1).txt → report_최종_1.txt
복사 Report 최종.txt → report_최종.txt
복사 notes.md → notes.md
복사 photo 01.png → photo_01.png
복사 photo 02.png → photo_02.png
복사 report FINAL.txt → report_final.txt
복사 sales Jan.csv → sales_jan.csv
복사 메모 .txt → 메모.txt
완료: 8 개 (원본 8 개는 그대로)
```

미리 보기에서는 **아무 파일도 만들어지지 않았고**, `--apply`를 붙이자 `practice_out/renamed`에 새 이름으로 8개가 복사되었습니다. 원본 8개는 그대로입니다.

## 3. ④ 오류 찾기: 이름이 겹치는 규칙

`code/08_rename_bug.py`는 이름 규칙에서 `(`부터 **뒤를 잘라 버립니다**(`split("(")[0]`).

```python
# 이름 규칙이 잘못된 정리: 어디가 문제일까요? (연습용 폴더에만 복사합니다)
import shutil
from pathlib import Path

from sandbox import make_inbox


def clean(name):
    path = Path(name)
    stem = path.stem.split("(")[0].strip().replace(" ", "_").lower()
    return stem + path.suffix.lower()


inbox = make_inbox()
out = Path("practice_out") / "renamed_bug"
out.mkdir(parents=True, exist_ok=True)
count = 0
for src in sorted(inbox.iterdir()):
    shutil.copy2(src, out / clean(src.name))
    count += 1

print("원본:", count, "개 →", "결과:", len(list(out.iterdir())), "개")
```

▶️ 실행함

```text
$ python 08_rename_bug.py
원본: 8 개 → 결과: 7 개
```

**오류 메시지 없이** 8개가 7개가 되었습니다. `Report 최종 (1).txt`와 `Report 최종.txt`가 **같은 이름** `report_최종.txt`가 되어 하나가 **덮어써졌기** 때문입니다. 위의 `08_rename.py`처럼 **겹침을 먼저 검사**하면 막을 수 있습니다.

## 4. 자주 나는 오류

▶️ 실행함

```text
--- ① 없는 원본을 복사
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    shutil.copy("data/없는파일.csv", "practice_out/x.csv")
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/shutil.py", line 428, in copy
    copyfile(src, dst, follow_symlinks=follow_symlinks)
    ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/shutil.py", line 260, in copyfile
    with open(src, 'rb') as fsrc:
         ~~~~^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'data/없는파일.csv'
```

`FileNotFoundError`는 **원본이 없다**는 뜻입니다. 복사 전에 `src.is_file()`로 확인하는 습관은 08-5에서 정리합니다.

## 5. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `.lower()`를 지우면 | 대문자가 그대로 남을 것 |
| 공백을 `_` 대신 `-`로 | `photo-01.png`처럼 될 것 |
| 날짜(가상)를 앞에 붙이려면 `clean`의 반환값을 어떻게 바꿀지 | 이 쪽에서는 실행하지 않았습니다. 짐작해 적어 보세요 |

## 👣 따라 하기

1. 규칙(`clean`)을 먼저 말로 적어 봅니다.
2. 미리 보기를 실행해 이름이 겹치지 않는지 눈으로 확인합니다.
3. 그다음에 `--apply`로 복사합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `이름이 겹칩니다`가 나온다 | 규칙을 바꿔 서로 다른 이름이 되게 합니다. 파일은 아직 복사되지 않았습니다 |
| 결과 폴더가 비어 있다 | `--apply`를 붙였는지 확인합니다 |

## ➡️ 다음 단계로

폴더를 종류별로 나누는 법은 [08-2](08-2-sort.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/08_*.py`, `code/08_errors_demo.sh`, `code/08_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 06-4. 경로와 폴더: pathlib
- 08-2. 폴더 정리하기
- 08-5. 자동화 안전수칙
