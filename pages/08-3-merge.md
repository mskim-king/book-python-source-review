<!--
**상태**: 🔵 검토 중
**분류**: 08. 소스 리뷰 실습 ①
**태그**: #자동화 #소스리뷰 #CSV
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

여러 CSV를 **한 파일로 합치는** 코드를 읽습니다. 06-5가 상품별 **합계**를 구했다면 이번에는 **행을 그대로 모으고**, 어느 파일에서 왔는지 `source` 칸을 더합니다.

![CSV 합치기 4컷 만화](../assets/p08-3-comic-merge.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- 합치기 전에 **머리글이 같은지** 확인합니다. 다르면 **조용히 합치지 않고** 오류로 멈춥니다.
- `csv.reader`로 읽으면 행은 **리스트**이고, `next(reader)`로 첫 줄(머리글)을 먼저 꺼낼 수 있습니다.
- 원본은 **읽기만** 하고 결과는 **새 파일**로 저장합니다.

[TOC]

> 🛡️ **이 장의 약속**: 원본은 **지우지도 바꾸지도 않고**, 먼저 **미리 보기**를 보고, 결과는 **새 폴더에 복사**합니다. 업무 파일이나 회사 공용 폴더에서는 그대로 실행하지 마세요.

## 1. 코드 읽기

`code/08_merge.py`입니다. 데이터는 06-2, 06-5의 `sales_jan.csv`, `sales_feb.csv`(가상)입니다. `code` 폴더로 이동(`cd code`)한 뒤 `python 파일이름.py`로 실행했습니다. 연습용 가짜 파일은 `practice_out` 폴더에만 만들어집니다.

```python
# CSV 합치기: 머리글이 같은지 확인하고 파일 이름 칸을 더합니다 (원본은 읽기만)
import csv
from pathlib import Path

files = sorted(Path("data").glob("sales_*.csv"))
rows = []
header = None
for file in files:
    with open(file, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        first = next(reader)
        if header is None:
            header = first
        elif first != header:
            raise ValueError(f"머리글이 다릅니다: {file.name}")
        for row in reader:
            rows.append(row + [file.name])

out = Path("practice_out")
out.mkdir(exist_ok=True)
with open(out / "merged.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header + ["source"])
    writer.writerows(rows)

print("파일", len(files), "개, 데이터 행", len(rows), "개")
print((out / "merged.csv").read_text(encoding="utf-8"))
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 5 | `sorted(Path("data").glob("sales_*.csv"))` | 합칠 파일을 이름 순으로 찾습니다 |
| 6~7 | `rows = []`, `header = None` | 모은 행과 기준 머리글을 담을 곳입니다 |
| 10~11 | `reader = csv.reader(f)`, `first = next(reader)` | 첫 줄(머리글)만 **먼저 꺼냅니다** |
| 12~15 | `if header is None: ... elif first != header: raise ...` | 처음엔 기준으로 삼고, 이후 파일은 **같은지 비교**해 다르면 멈춥니다 |
| 16~17 | `for row in reader: rows.append(row + [file.name])` | 행 끝에 **파일 이름 칸**을 붙여 모읍니다 |
| 23~24 | `writerow(header + ["source"])`, `writerows(rows)` | 머리글은 **한 번만**, 행은 **한꺼번에** 씁니다 |

![CSV 합치기](../assets/p08-3-flow-merge.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python 08_merge.py
파일 2 개, 데이터 행 6 개
product,qty,price,source
펜,7,1200,sales_feb.csv
노트,8,3500,sales_feb.csv
지우개,20,500,sales_feb.csv
펜,10,1200,sales_jan.csv
노트,5,3500,sales_jan.csv
가방,1,12000,sales_jan.csv
```

파일 2개의 데이터 행 3 + 3 = 6개가 모였고, 머리글은 **한 번만** 나옵니다. `sorted` 때문에 `sales_feb.csv`가 먼저입니다.

## 3. 자주 나는 오류

▶️ 실행함

```text
--- ③ 머리글 이름이 틀림
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    print(row["가격"])
          ~~~^^^^^^^^
KeyError: '가격'
```

`KeyError: '가격'`은 머리글에 **그 이름표가 없다**는 뜻입니다(실제 머리글은 `price`). 합치기 전에 머리글을 비교하는 이유입니다.

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `sales_mar.csv`(가상)를 `data`에 만들고 다시 실행 | 코드를 고치지 않아도 합쳐질 것(머리글이 같다면) |
| 새 파일 머리글을 `product,qty,cost`로 | `머리글이 다릅니다` 오류로 멈출 것 |
| `source` 칸을 빼려면 | `row + [file.name]`과 머리글 줄을 어떻게 바꿀지 적어 보기(실행하지 않음) |

## 👣 따라 하기

1. 머리글을 비교하는 부분(`if`·`elif`)을 먼저 읽습니다.
2. 실행해 행 수가 3 + 3 = 6인지 확인합니다.
3. 결과 CSV를 열어 `source` 칸을 확인합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `머리글이 다릅니다`로 멈춘다 | 두 파일의 첫 줄(철자·순서)을 비교하고 한쪽을 맞춥니다. 원본을 바로 고치지 말고 **복사본**에서 고칩니다 |
| 한글이 깨진다 | 저장·읽기 모두 `encoding="utf-8"`인지 확인합니다 |

## ➡️ 다음 단계로

결과를 글로 정리하는 법은 [08-4](08-4-report.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/08_*.py`, `code/08_errors_demo.sh`, `code/08_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 06-2. CSV 읽고 쓰기
- 06-5. 소스 리뷰: 매출 CSV 합치기
- 08-5. 자동화 안전수칙
