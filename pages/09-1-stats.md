<!--
**상태**: 🔵 검토 중
**분류**: 09. 소스 리뷰 실습 ②
**태그**: #분석 #소스리뷰
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

분석의 첫걸음은 **숫자 묶음을 한눈에 요약**하는 것입니다. 합계, 평균, 중앙값, 최소·최대를 표준 라이브러리 `statistics`로 구합니다. 그리고 **평균이 속을 때**도 봅니다.

![요약 통계 구하기 4컷 만화](../assets/p09-1-comic-stats.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- `sum`, `min`, `max`는 기본 함수이고, 평균·중앙값은 `statistics.mean`, `statistics.median`입니다.
- 평균은 **아주 큰 값(이상값) 하나에 크게 흔들리고**, 중앙값은 덜 흔들립니다.
- CSV에서 읽은 값은 글자이므로 **`int()`로 바꾼 뒤** 계산합니다(06-2).

[TOC]

[[TIP("📊 데이터 모양")]]
`monthly_sales.csv`의 칸은 `month`(월), `region`(지역), `product`(상품), `qty`(수량), `amount`(금액)입니다. 예: `2026-01,서울,펜,10,12000`. 모든 값은 이 책을 위해 만든 **가상 숫자**입니다.
[[/TIP]]

## 1. 코드 읽기

`code/09_stats.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 `python 파일이름.py`로 실행했습니다. 데이터 `code/data/monthly_sales.csv`는 **가상**의 월별 매출 24행(2026년 1~6월, 서울·부산, 펜·노트)입니다.

```python
# 요약 통계 구하기 (가상 데이터)
import csv
import statistics

with open("data/monthly_sales.csv", encoding="utf-8", newline="") as f:
    amounts = [int(row["amount"]) for row in csv.DictReader(f)]

print("행 수:", len(amounts))
print("합계:", sum(amounts))
print("평균:", round(statistics.mean(amounts), 1))
print("중앙값:", statistics.median(amounts))
print("최소·최대:", min(amounts), max(amounts))

small = [10, 11, 12, 13, 14]
with_outlier = small + [1000]
print("평균:", statistics.mean(small), "→", round(statistics.mean(with_outlier), 1))
print("중앙값:", statistics.median(small), "→", statistics.median(with_outlier))
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 5~6 | `amounts = [int(row["amount"]) for row in csv.DictReader(f)]` | 금액 칸만 **숫자로 바꿔 리스트**에 모읍니다(한 줄로 쓰는 `[... for ...]` 방식입니다) |
| 8~9 | `len(amounts)`, `sum(amounts)` | 행 수와 합계 |
| 10 | `statistics.mean(amounts)` | **평균**(모두 더해 개수로 나눔) |
| 11 | `statistics.median(amounts)` | **중앙값**(크기순으로 세웠을 때 가운데 값) |
| 14~17 | `small`, `with_outlier` | 값 5개에 **1000이라는 튀는 값**을 더해 평균과 중앙값이 어떻게 변하는지 비교합니다 |

![평균과 중앙값](../assets/p09-1-cards-stats.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python 09_stats.py
행 수: 24
합계: 404400
평균: 16850
중앙값: 15600.0
최소·최대: 6000 35000
평균: 12 → 176.7
중앙값: 12 → 12.5
```

| 항목 | 값 | 읽는 법 |
|---|---|---|
| 행 수 | 24 | 월 6 × 지역 2 × 상품 2 |
| 합계 | 404,400 | 6개월 전체 매출(가상) |
| 평균 / 중앙값 | 16,850 / 15,600 | 비슷하지만 같지는 않음 |
| 평균 `12 → 176.7` | | **1000 하나**가 평균을 12에서 176.7로 끌어올림 |
| 중앙값 `12 → 12.5` | | 중앙값은 거의 그대로 |

[[TIP("🔍 평균만 보지 마세요")]]
숫자 묶음에 **튀는 값**이 섞여 있으면 평균이 현실을 잘못 보여 줄 수 있습니다. 평균과 중앙값이 **많이 다르면** 튀는 값이 있는지 먼저 의심하세요. 어떤 값을 빼도 되는지는 **업무 기준**으로 사람이 판단해야 합니다.
[[/TIP]]

## 3. 자주 나는 오류

▶️ 실행함

```text
--- ① 빈 목록의 평균
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    statistics.mean([])
    ~~~~~~~~~~~~~~~^^^^
  File "/usr/local/lib/python3.13/statistics.py", line 490, in mean
    raise StatisticsError('mean requires at least one data point')
statistics.StatisticsError: mean requires at least one data point
```

`statistics.mean`은 **빈 목록**을 받으면 `StatisticsError`를 냅니다. 필터 결과가 0개일 수 있을 때는 `if amounts:`로 먼저 확인합니다.

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `with_outlier`의 `1000`을 `20`으로 | 평균은 덜 변할 것 |
| `statistics.mode`로 가장 많이 나온 값 구하기 | 이 쪽에서는 실행하지 않았습니다. 공식 문서에서 찾아보세요 |
| 금액 대신 `qty` 칸으로 같은 통계를 | 수량의 합계·평균이 나올 것(직접 확인) |

## 👣 따라 하기

1. `amounts`가 어떤 값들의 리스트인지 먼저 설명합니다.
2. 실행해 평균과 중앙값의 차이를 확인합니다.
3. 튀는 값을 바꿔 평균이 어떻게 변하는지 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `ValueError`가 난다 | 금액 칸에 숫자가 아닌 글자가 섞여 있지 않은지 확인합니다(07-2) |
| `StatisticsError`가 난다 | 빈 목록이 아닌지 확인합니다 |

## ➡️ 다음 단계로

묶어서 세는 법은 [09-2](09-2-group.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/09_*.py`, `code/09_errors_demo.sh`, `code/09_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 03-2. for
- 06-2. CSV 읽고 쓰기
- 09-2. 묶어 세기: 집계 코드 읽기
