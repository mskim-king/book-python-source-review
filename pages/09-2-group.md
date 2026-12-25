<!--
**상태**: 🔵 검토 중
**분류**: 09. 소스 리뷰 실습 ②
**태그**: #분석 #소스리뷰
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

분석에서 가장 자주 하는 일이 **묶어 세기(집계)** 입니다. 지역별, 상품별, 월별 합계를 `defaultdict`와 `Counter`로 구하는 코드를 읽습니다.

![묶어 세기 4컷 만화](../assets/p09-2-comic-group.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- `defaultdict(int)`는 **처음 보는 이름표도 0에서 시작**해 `+=`로 바로 더할 수 있게 해 줍니다(06-5의 `get(..., 0)`을 짧게 만든 것).
- `Counter`는 **개수를 세는** 도구입니다. 합계가 아니라 **몇 번 나왔는지**를 셉니다.
- `max(딕셔너리, key=딕셔너리.get)`은 **값이 가장 큰 이름표**를 찾습니다.

[TOC]

[[TIP("📊 데이터 모양")]]
`monthly_sales.csv`의 칸은 `month`(월), `region`(지역), `product`(상품), `qty`(수량), `amount`(금액)입니다. 예: `2026-01,서울,펜,10,12000`. 모든 값은 이 책을 위해 만든 **가상 숫자**입니다.
[[/TIP]]

## 1. 코드 읽기

`code/09_group.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 `python 파일이름.py`로 실행했습니다. 데이터 `code/data/monthly_sales.csv`는 **가상**의 월별 매출 24행(2026년 1~6월, 서울·부산, 펜·노트)입니다.

```python
# 묶어 세기: 지역별·상품별·월별 합계 (가상 데이터)
import csv
from collections import Counter, defaultdict

with open("data/monthly_sales.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

by_region = defaultdict(int)
by_product = defaultdict(int)
by_month = defaultdict(int)
for row in rows:
    amount = int(row["amount"])
    by_region[row["region"]] += amount
    by_product[row["product"]] += amount
    by_month[row["month"]] += amount

print(dict(by_region))
print(dict(by_product))
print(dict(by_month))
print(Counter(row["region"] for row in rows))
print(max(by_month, key=by_month.get))
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 3 | `from collections import Counter, defaultdict` | 개수 세기와 기본값 딕셔너리 도구 |
| 6 | `rows = list(csv.DictReader(f))` | 전체 행을 **리스트로 한 번에** 읽어 둡니다 |
| 8~10 | `defaultdict(int)` 세 개 | 지역·상품·월별 합계를 담을 **빈 상자 세 개**입니다 |
| 11~15 | `for row in rows:` | 한 행으로 **세 군데에 동시에** 더합니다 |
| 17~19 | `print(dict(...))` | `defaultdict`를 보통 딕셔너리로 바꿔 보여 줍니다 |
| 20 | `Counter(row["region"] for row in rows)` | 지역별 **행의 개수**를 셉니다 |
| 21 | `max(by_month, key=by_month.get)` | 합계가 **가장 큰 달**을 찾습니다 |

![묶어 세기의 원리](../assets/p09-2-flow-group.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python 09_group.py
{'서울': 253500, '부산': 150900}
{'펜': 152400, '노트': 252000}
{'2026-01': 47200, '2026-02': 57800, '2026-03': 55300, '2026-04': 74300, '2026-05': 75400, '2026-06': 94400}
Counter({'서울': 12, '부산': 12})
2026-06
```

서울 253,500 + 부산 150,900 = 404,400으로 09-1의 **전체 합계와 같습니다.** 묶어 센 합계를 모두 더해 **전체와 맞는지 확인**하는 습관이 중요합니다. 월별은 6월(94,400)이 가장 큽니다.

## 3. 자주 나는 오류

▶️ 실행함

```text
--- ③ CSV에서 읽은 글자를 그대로 더함
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    print(sum(["10", "20"]))
          ~~~^^^^^^^^^^^^^^
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

CSV에서 읽은 값은 **글자**라서 `sum`이 `TypeError`를 냅니다. 이 코드에서 `int(row["amount"])`로 바꾸는 이유입니다.

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `by_month`를 `(월, 지역)` 짝으로 묶으려면 | 이름표를 `(row["month"], row["region"])`로 바꿔 보기(이 쪽에서는 실행하지 않음) |
| `Counter`로 상품별 행 수 세기 | 펜·노트 각각 12일 것 |
| `max`를 `min`으로 | 합계가 가장 작은 달(1월)이 나올 것 |

## 👣 따라 하기

1. 세 개의 합계 상자가 각각 무엇을 담는지 말해 봅니다.
2. 실행해 세 합계의 총합이 같은지(404,400) 확인합니다.
3. 한 칸만 바꿔 다른 기준(예: 상품 × 지역)으로 묶어 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `KeyError`가 난다 | `defaultdict`가 아닌 보통 딕셔너리에 없는 이름표를 `+=` 하고 있지 않은지 확인합니다 |
| 합계가 전체와 안 맞는다 | 읽은 행을 빠뜨리거나 두 번 더하지 않았는지 확인합니다 |

## ➡️ 다음 단계로

표로 보는 법은 [09-3](09-3-table.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/09_*.py`, `code/09_errors_demo.sh`, `code/09_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 04-2. 딕셔너리
- 06-5. 소스 리뷰: 매출 CSV 합치기
- 09-1. 요약 통계 구하기
