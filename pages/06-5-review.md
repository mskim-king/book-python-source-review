<!--
**상태**: 🔵 검토 중
**분류**: 06. 파일과 데이터
**태그**: #소스리뷰 #CSV
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

06장의 파일·CSV·경로를 함께 쓰는 **짧은 완성 코드**를 읽습니다. 1월·2월 매출 CSV(가상)를 읽어 **상품별 합계**를 새 파일로 저장합니다. 원본은 **읽기만** 합니다.

![소스 리뷰 4컷 만화](../assets/p06-5-comic-review.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- 읽기 순서는 훑기 → 한 줄씩 → 결과 → 하나만 고치기 → 내 말로 설명입니다(00-2).
- `glob`으로 파일을 찾고, `DictReader`로 읽고, 딕셔너리에 **상품별로 더한** 뒤 새 CSV로 씁니다.
- 합칠 때 쓰기 모드를 **반복문 안에서** `"w"`로 열면 **마지막 파일만 남습니다.**

[TOC]

## 1. ① 훑기와 ② 한 줄씩 읽기

데이터는 `code/data/sales_jan.csv`(06-2)와 `code/data/sales_feb.csv`(가상)입니다.

```text
product,qty,price
펜,7,1200
노트,8,3500
지우개,20,500
```

`code/06_review.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 실행했습니다. 연습 결과 파일은 모두 `practice_out` 폴더에만 만들어집니다.

```python
# 1월·2월 매출 CSV를 합쳐 상품별 합계를 만듭니다 (가상 데이터, 원본은 읽기만 함)
import csv
from pathlib import Path

totals = {}
for file in sorted(Path("data").glob("sales_*.csv")):
    with open(file, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            amount = int(row["qty"]) * int(row["price"])
            totals[row["product"]] = totals.get(row["product"], 0) + amount

out = Path("practice_out")
out.mkdir(exist_ok=True)
with open(out / "sales_all.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["product", "total"])
    for product, total in totals.items():
        writer.writerow([product, total])

print(totals)
print("전체:", sum(totals.values()))
```

| 줄 | 한 줄 해설 |
|---|---|
| 7 | 합계를 담을 **빈 딕셔너리**입니다(상품 이름 → 합계) |
| 8 | `data` 폴더의 `sales_*.csv`를 **이름 순으로** 하나씩 꺼냅니다 |
| 9~10 | 원본은 **읽기 모드**로 열고 `DictReader`로 행을 읽습니다 |
| 11 | 한 행의 금액 = 수량 × 가격(글자를 `int`로 바꿈) |
| 12 | `totals.get(상품, 0) + 금액`: **처음 보는 상품은 0에서 시작**해 더합니다 |
| 14~16 | 연습용 폴더를 만들고 **새 파일** `sales_all.csv`를 엽니다 |
| 17~20 | 머리글을 쓰고, 상품별 합계를 한 행씩 씁니다 |
| 22~23 | 결과를 화면에 보여 줍니다 |

![매출 CSV 합치기](../assets/p06-5-flow-review.png)

## 2. ③ 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python 06_review.py
{'펜': 20400, '노트': 45500, '지우개': 10000, '가방': 12000}
전체: 87900
```

| 상품 | 1월 | 2월 | 합계 |
|---|---|---|---|
| 펜 | 12,000 | 8,400 | 20,400 |
| 노트 | 17,500 | 28,000 | 45,500 |
| 가방 | 12,000 | - | 12,000 |
| 지우개 | - | 10,000 | 10,000 |

전체 87,900은 위 합계를 모두 더한 값입니다. 1월 41,500(06-2)과 2월 46,400의 합과 같습니다.

## 3. ④ 하나만 고치기

**고쳐 보기 ① 오류 찾기**: `code/06_review_bug.py`입니다.

```python
# 결과 파일에 한 파일 분량만 남는 합치기: 어디가 틀렸을까요? (가상 데이터)
import csv
from pathlib import Path

out = Path("practice_out")
out.mkdir(exist_ok=True)
for file in sorted(Path("data").glob("sales_*.csv")):
    with open(file, encoding="utf-8", newline="") as src:
        rows = list(csv.reader(src))
    with open(out / "merged_bug.csv", "w", encoding="utf-8", newline="") as dst:
        csv.writer(dst).writerows(rows)

print((out / "merged_bug.csv").read_text(encoding="utf-8"))
```

▶️ 실행함

```text
$ python 06_review_bug.py
product,qty,price
펜,10,1200
노트,5,3500
가방,1,12000
```

두 파일을 합친 결과를 기대했지만 **1월 데이터만** 남았습니다. 반복문 **안에서** 결과 파일을 `"w"`로 열 때마다 이전 내용이 **지워졌기** 때문입니다(`sorted` 순서상 마지막 파일은 `sales_jan.csv`). 오류 메시지는 없습니다.

| 고치는 방법 | 설명 |
|---|---|
| 방법 A | 결과 파일을 **반복문 밖에서 한 번만** `"w"`로 열고 모든 행을 씁니다 |
| 방법 B | 모든 행을 리스트에 모은 뒤 **반복이 끝난 뒤** 한 번 씁니다 |
| ② 파일 추가 | `sales_mar.csv`(가상)를 만들어 두고 다시 실행하면 **코드를 고치지 않아도** 합계에 들어가는지 짐작해 확인합니다 |
| ③ 큰 순서로 | 합계가 큰 상품부터 보이게 하려면 `sorted(totals.items(), key=...)`를 찾아봅니다(이 쪽에서는 실행하지 않았습니다) |

## 4. ⑤ 내 말로 설명하기

"`data` 폴더의 매출 CSV를 하나씩 읽어 상품별 금액을 딕셔너리에 더하고, 결과를 새 CSV로 저장하는 코드입니다. 원본은 읽기만 합니다."

> 고쳐 보기 ②~③의 결과는 이 쪽에서 실행하지 않았습니다. 짐작하고 직접 실행해 확인하세요.

## 👣 따라 하기

1. `totals`가 파일마다 어떻게 늘어나는지 종이에 적어 봅니다.
2. 실행해 전체 87,900을 확인하고 `practice_out/sales_all.csv`를 엽니다.
3. 버그 코드를 실행해 한 파일 분량만 남는 이유를 내 말로 설명합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `FileNotFoundError`가 난다 | `code` 폴더에서 실행했는지, `data` 폴더가 있는지 확인합니다 |
| 결과에 일부만 있다 | `"w"`로 여는 위치가 반복문 안이 아닌지 확인합니다 |

## ➡️ 다음 단계로

다음 장은 07장 '오류와 디버깅'입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_*.py`, `code/06_errors_demo.sh`, `code/06_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 06-2. CSV 읽고 쓰기
- 06-4. 경로와 폴더: pathlib
- 08-3. 파일 합치기
- 00-2. 소스 리뷰로 읽는 법
