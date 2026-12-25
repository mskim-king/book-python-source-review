<!--
**상태**: 🔵 검토 중
**분류**: 06. 파일과 데이터
**태그**: #파일
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

파일이 어디 있는지 가리키는 주소가 **경로**입니다. `pathlib`의 `Path`로 경로를 만들고, 파일이 있는지 확인하고, 폴더 안의 파일을 찾습니다. 이 쪽의 예제는 **읽기와 폴더 만들기만** 하며 파일을 지우지 않습니다.

![경로와 폴더 4컷 만화](../assets/p06-4-comic-path.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- `Path("폴더") / "파일"`처럼 `/`로 경로를 **이어 붙입니다**.
- `name`, `stem`, `suffix`, `parent`로 경로의 **조각**을 얻고, `exists()`, `is_file()`, `is_dir()`로 **확인**합니다.
- `glob("*.csv")`는 폴더 안에서 **패턴이 맞는 파일**을 찾고, `sorted`로 정렬해 순서를 고정합니다.

[TOC]

## 1. 코드 읽기

`code/06_path.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 실행했습니다. 연습 결과 파일은 모두 `practice_out` 폴더에만 만들어집니다.

```python
# 경로와 폴더: pathlib
from pathlib import Path

p = Path("data") / "sales_jan.csv"
print(p)
print(p.name, p.stem, p.suffix, p.parent)
print(p.exists(), Path("data/없는파일.csv").exists())
print(Path("data").is_dir(), p.is_file())

for item in sorted(Path("data").glob("*.csv")):
    print(item.name)

new_dir = Path("practice_out") / "sub"
new_dir.mkdir(parents=True, exist_ok=True)
print(new_dir.exists())
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 4 | `Path("data") / "sales_jan.csv"` | 폴더와 파일 이름을 **이어 붙인 경로**입니다 |
| 6 | `p.name, p.stem, p.suffix, p.parent` | 파일 이름, 확장자 뺀 이름, 확장자, 들어 있는 폴더 |
| 7 | `p.exists()` | 그 경로에 **있는지** 확인합니다 |
| 8 | `is_dir()`, `is_file()` | 폴더인지, 파일인지 확인합니다 |
| 10~11 | `sorted(Path("data").glob("*.csv"))` | `data` 폴더에서 **`.csv`로 끝나는 파일**을 이름 순으로 찾습니다 |
| 13~14 | `mkdir(parents=True, exist_ok=True)` | 폴더를 만듭니다. 중간 폴더도 함께, 이미 있어도 오류 없이 |

![경로의 조각](../assets/p06-4-cards-path.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python 06_path.py
data/sales_jan.csv
sales_jan.csv sales_jan .csv data
True False
True True
sales_feb.csv
sales_jan.csv
True
```

[[TIP("📍 상대 경로와 실행 위치")]]
`data/sales_jan.csv`처럼 폴더 이름으로 시작하는 경로는 **파이썬을 실행한 위치(현재 폴더)** 를 기준으로 찾습니다. 같은 코드라도 다른 폴더에서 실행하면 `FileNotFoundError`가 날 수 있습니다. 이 쪽의 결과는 `code` 폴더에서 실행해 얻었습니다. 현재 폴더를 확인하는 방법은 이 쪽에서 실행하지 않았습니다.
[[/TIP]]

## 3. 파일을 다루는 안전 습관

- 원본 폴더는 **읽기만** 하고, 결과는 **새 폴더·새 이름**으로 저장합니다.
- 파일을 지우거나 이름을 바꾸는 자동화는 **복사본으로 먼저** 해 보고, 실제로 바꾸기 전에 **무엇이 바뀔지 출력(미리 보기)** 합니다(08장).
- 회사 PC의 공용 폴더·업무 파일에서는 연습하지 않습니다.

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `glob("*.csv")`를 `glob("*")`로 | 폴더 안의 모든 이름이 나올 것 |
| `p.suffix`를 `p.with_suffix(".txt")`로 출력 | `data/sales_jan.txt`가 보일 것(이름만 만들 뿐 파일은 바뀌지 않음) |
| 다른 폴더(`cd ..`)에서 실행 | 폴더를 못 찾는 결과가 나올 것 |

## 👣 따라 하기

1. `name`·`stem`·`suffix`·`parent`를 경로 한 줄에 손가락으로 짚어 봅니다.
2. 실행해 `data` 폴더의 CSV 두 개가 나오는지 확인합니다.
3. 다른 폴더에서 실행해 어떻게 달라지는지 비교해 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `exists()`가 `False`다 | 현재 폴더(실행 위치)와 철자를 확인합니다 |
| Windows 경로의 `\`가 이상하다 | `Path("폴더") / "파일"`로 이어 붙이면 운영체제에 맞게 처리됩니다(❓ Windows에서 확인하지 못함) |

## ➡️ 다음 단계로

이 장의 마무리 소스 리뷰는 [06-5](06-5-review.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_*.py`, `code/06_errors_demo.sh`, `code/06_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 05-3. import와 표준 라이브러리 지도
- 06-1. 텍스트 파일 읽고 쓰기
- 08-1. 파일 이름 정리하기
