<!--
**상태**: 🔵 검토 중
**분류**: 08. 소스 리뷰 실습 ①
**태그**: #자동화 #소스리뷰
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

한 폴더에 섞여 있는 파일을 **문서·표·이미지**처럼 종류별 폴더로 나누는 코드를 읽습니다. 이번에도 **미리 보기 → 복사** 순서입니다.

![폴더 정리하기 4컷 만화](../assets/p08-2-comic-sort.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- 확장자(`suffix`)를 보고 **어느 묶음인지** 딕셔너리로 찾습니다. 모르는 확장자는 `기타`로 보냅니다.
- `dict.get(키, 기본값)`으로 **없는 확장자도 오류 없이** 처리합니다(04-2).
- 이미 같은 이름이 있으면 **건너뛰어** 덮어쓰지 않습니다.

[TOC]

> 🛡️ **이 장의 약속**: 원본은 **지우지도 바꾸지도 않고**, 먼저 **미리 보기**를 보고, 결과는 **새 폴더에 복사**합니다. 업무 파일이나 회사 공용 폴더에서는 그대로 실행하지 마세요.

## 1. 코드 읽기

`code/08_sort.py`입니다. 연습용 가짜 파일은 08-1과 같습니다. `code` 폴더로 이동(`cd code`)한 뒤 `python 파일이름.py`로 실행했습니다. 연습용 가짜 파일은 `practice_out` 폴더에만 만들어집니다.

```python
# 폴더 정리: 확장자별로 나눠 "복사"합니다 (미리 보기 먼저)
import shutil
import sys
from pathlib import Path

from sandbox import make_inbox

GROUPS = {".txt": "문서", ".md": "문서", ".csv": "표", ".png": "이미지"}

inbox = make_inbox()
out = Path("practice_out") / "sorted"
apply = "--apply" in sys.argv

counts = {}
for src in sorted(inbox.iterdir()):
    group = GROUPS.get(src.suffix.lower(), "기타")
    dst = out / group / src.name
    counts[group] = counts.get(group, 0) + 1
    print(("복사" if apply else "미리보기"), group, "←", src.name)
    if apply:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            print("  이미 있어서 건너뜀")
        else:
            shutil.copy2(src, dst)
print(counts)
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 8 | `GROUPS = {".txt": "문서", ...}` | 확장자 → 묶음 이름 표입니다 |
| 16 | `GROUPS.get(src.suffix.lower(), "기타")` | 표에 없으면 `기타`로 보냅니다 |
| 17 | `dst = out / group / src.name` | 복사해 갈 **새 경로**를 만듭니다 |
| 18 | `counts[group] = counts.get(group, 0) + 1` | 묶음별 **개수를 셉니다**(06-5와 같은 방식) |
| 19 | `print(("복사" if apply else "미리보기"), ...)` | 옵션에 따라 문구만 바꿔 같은 줄로 보여 줍니다 |
| 20~25 | `dst.parent.mkdir(...)`, `dst.exists()`, `copy2` | 폴더를 만들고, **있으면 건너뛰고**, 없으면 복사합니다 |

![종류별로 나누기](../assets/p08-2-cards-sort.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`) — 미리 보기

```text
$ python 08_sort.py
미리보기 문서 ← Report 최종 (1).txt
미리보기 문서 ← Report 최종.txt
미리보기 문서 ← notes.md
미리보기 이미지 ← photo 01.png
미리보기 이미지 ← photo 02.png
미리보기 문서 ← report FINAL.txt
미리보기 표 ← sales Jan.csv
미리보기 문서 ← 메모 .txt
{'문서': 5, '이미지': 2, '표': 1}
```

▶️ 실행함 — 적용(복사)

```text
$ python 08_sort.py --apply
복사 문서 ← Report 최종 (1).txt
복사 문서 ← Report 최종.txt
복사 문서 ← notes.md
복사 이미지 ← photo 01.png
복사 이미지 ← photo 02.png
복사 문서 ← report FINAL.txt
복사 표 ← sales Jan.csv
복사 문서 ← 메모 .txt
{'문서': 5, '이미지': 2, '표': 1}
```

문서 5, 이미지 2, 표 1입니다(`notes.md`도 문서로 묶었습니다). 미리 보기와 적용에서 **개수가 같은지** 먼저 확인하면 안심됩니다.

## 3. 자주 나는 오류

▶️ 실행함

```text
--- ② 파일 자리에 폴더 경로를 줌
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    open("data", encoding="utf-8")
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
IsADirectoryError: [Errno 21] Is a directory: 'data'
```

`IsADirectoryError`는 **파일을 열려는데 폴더 경로를 줬다**는 뜻입니다. 폴더인지 파일인지 `is_dir()`, `is_file()`로 확인할 수 있습니다(06-4).

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `GROUPS`에 `".md": "메모"`로 바꾸기 | `notes.md`만 `메모`로 갈 것 |
| `"기타"`를 `"미분류"`로 | 모르는 확장자의 폴더 이름이 바뀔 것(연습 파일에는 해당 없음) |
| `copy2`를 지우고 미리 보기만 남기기 | 복사 없이 개수만 확인하게 됨 |

## 👣 따라 하기

1. 묶음 표(`GROUPS`)를 먼저 읽습니다.
2. 미리 보기의 개수를 손으로 세어 맞는지 확인합니다.
3. `--apply` 뒤 폴더 구조를 파일 탐색기로 직접 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `기타`가 너무 많다 | `GROUPS`에 확장자를 추가합니다 |
| 파일이 안 보인다 | `practice_out/sorted` 아래 폴더를 확인합니다 |

## ➡️ 다음 단계로

CSV를 합치는 법은 [08-3](08-3-merge.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/08_*.py`, `code/08_errors_demo.sh`, `code/08_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 04-2. 딕셔너리
- 08-1. 파일 이름 일괄 정리
- 08-5. 자동화 안전수칙
