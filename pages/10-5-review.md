<!--
**상태**: 🔵 검토 중
**분류**: 10. 소스 리뷰 실습 ③
**태그**: #소스리뷰 #스킬
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

10장의 인자·입출력·키 관리를 모아 **스킬용 스크립트 전체**(`summarize.py`)를 읽습니다. 그리고 **결과에 로그가 섞여** 다른 프로그램이 읽지 못하는 흔한 버그를 고쳐 봅니다.

![소스 리뷰 4컷 만화](../assets/p10-5-comic-review.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- 읽기 순서는 훑기 → 한 줄씩 → 결과 → 하나만 고치기 → 내 말로 설명입니다(00-2).
- 좋은 스킬용 스크립트의 모양: **인자로 받고, 원본은 읽기만 하고, 결과는 표준 출력, 로그는 표준 오류, 실패는 종료 코드**.
- 결과 JSON 앞에 **`print("계산 중...")`** 같은 글을 표준 출력으로 내보내면 **JSON이 깨집니다.**

[TOC]

> ⚠️ 이 장의 `skill_demo`는 **이 책을 위해 만든 가상 연습 예시**이며 실제 스킬이 아닙니다. 스킬이 동작하는 환경(Claude)에서 이 스크립트를 실행해 보지는 못했고, **이 컴퓨터에서 명령줄로만** 실행했습니다.

## 1. ① 훑기와 ② 한 줄씩 읽기

`code/skill_demo/scripts/summarize.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 실행했습니다.

```python
"""CSV 한 칸을 요약하는 연습용 스크립트 (가상 스킬 예시)"""
import argparse
import csv
import json
import statistics
import sys


def main():
    parser = argparse.ArgumentParser(description="CSV 한 칸 요약")
    parser.add_argument("--input", required=True, help="읽을 CSV 파일")
    parser.add_argument("--column", required=True, help="요약할 칸 이름")
    parser.add_argument("--top", type=int, default=3, help="보여 줄 큰 값 개수")
    parser.add_argument("--json", action="store_true", help="JSON으로 출력")
    args = parser.parse_args()

    print(f"읽는 중: {args.input}", file=sys.stderr)
    try:
        with open(args.input, encoding="utf-8", newline="") as f:
            values = [int(row[args.column]) for row in csv.DictReader(f)]
    except FileNotFoundError:
        print(f"오류: 파일이 없습니다: {args.input}", file=sys.stderr)
        sys.exit(1)
    except KeyError:
        print(f"오류: 칸 이름이 없습니다: {args.column}", file=sys.stderr)
        sys.exit(1)

    result = {
        "rows": len(values),
        "sum": sum(values),
        "mean": round(statistics.mean(values), 1),
        "max": max(values),
        "top": sorted(values, reverse=True)[: args.top],
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print(f"행 {result['rows']}개, 합계 {result['sum']:,}, 평균 {result['mean']:,}")
        print(f"최댓값 {result['max']:,}, 상위 {args.top}개 {result['top']}")


if __name__ == "__main__":
    main()
```

| 줄 | 한 줄 해설 |
|---|---|
| 10~15 | **인자 네 개**(`--input`, `--column` 필수, `--top`, `--json`)를 받습니다(10-2) |
| 17 | 안내 `읽는 중`은 **표준 오류**로 보냅니다 |
| 18~20 | CSV를 **읽기만** 하고 한 칸을 숫자 리스트로 만듭니다(06-2). 파일을 쓰거나 지우지 않습니다 |
| 21~26 | 파일이 없거나 칸 이름이 틀리면 **안내 후 종료 코드 1**로 끝냅니다 |
| 28~34 | 합계·평균·최댓값·상위 값을 **딕셔너리**로 모읍니다(09장) |
| 35~39 | `--json`이면 **JSON 한 줄만**, 아니면 사람이 읽는 두 줄을 **표준 출력**으로 냅니다 |
| 42~43 | 이 파일을 **직접 실행했을 때만** `main()`을 부릅니다(05-5) |

![스킬용 스크립트의 흐름](../assets/p10-5-flow-review.png)

### 이 스크립트가 하지 않는 것

- 원본 파일을 **고치거나 지우지 않습니다.**
- **인터넷으로 보내지 않습니다.** 키도 쓰지 않습니다.
- 그래서 `SKILL.md`가 이 스크립트를 불러도 **읽기와 계산**에 그칩니다(이 책의 판단입니다).

## 2. ③ 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python skill_demo/scripts/summarize.py --input data/monthly_sales.csv --column amount --json
읽는 중: data/monthly_sales.csv
{"rows": 24, "sum": 404400, "mean": 16850, "max": 35000, "top": [35000, 31500, 28000]}
```

(위 결과는 표준 오류 `읽는 중` 줄과 표준 출력 JSON을 함께 보인 것입니다.)

▶️ 실행함 — 잘못 부르면

```text
--- ① 없는 파일 이름을 줌
읽는 중: data/없는파일.csv
오류: 파일이 없습니다: data/없는파일.csv
종료 코드: 1
```

```text
--- ② 칸 이름이 틀림
읽는 중: data/monthly_sales.csv
오류: 칸 이름이 없습니다: 금액
종료 코드: 1
```

파일 이름이나 칸 이름이 틀리면 **오류 안내 + 종료 코드 1**로 끝납니다.

## 3. ④ 하나만 고치기

**고쳐 보기 ① 오류 찾기**: `code/10_review_bug.py`입니다(가상 데이터).

```python
# 결과를 JSON으로 내보내는 스크립트: 어디가 문제일까요? (가상 데이터)
import json

values = [10, 20, 30]
print("계산 중...")
print(json.dumps({"sum": sum(values)}))
```

`code/10_review_demo.sh`로, 고친 스크립트와 이 스크립트를 **같은 방법으로** 다른 프로그램에 이어 보았습니다.

▶️ 실행함

```text
$ bash 10_review_demo.sh
--- ① 고친 스킬 스크립트: 로그는 표준 오류, 결과는 표준 출력
404400
--- ② 로그가 결과에 섞인 스크립트
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import json,sys; print(json.load(sys.stdin)["sum"])
                           ~~~~~~~~~^^^^^^^^^^^
  File "/usr/local/lib/python3.13/json/__init__.py", line 298, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/usr/local/lib/python3.13/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/local/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

① 고친 스킬 스크립트는 로그가 표준 오류에 있어 **`404400`을 꺼냈습니다.** ② 이 스크립트는 `계산 중...`이 **표준 출력에** 섞여 JSON으로 읽을 수 없어 `JSONDecodeError`가 났습니다. 이런 오류는 **스크립트 단독 실행에서는 안 보이고**, 다른 프로그램이 이어 읽을 때 드러납니다.

| 고치는 방법 | 설명 |
|---|---|
| 방법 A | `print("계산 중...", file=sys.stderr)`로 **표준 오류**에 냅니다 |
| 방법 B | 로그 줄을 지웁니다 |

| 고쳐 보기 | 해 볼 것 |
|---|---|
| ② 방법 A 적용 | 고친 뒤 `10_review_demo.sh`의 ②처럼 이어 읽어 봅니다 |
| ③ 옵션 더하기 | `summarize.py`에 `--min` 옵션을 더해 그 값 이상만 요약하려면 어디를 바꿀지 적어 보기(실행하지 않음) |
| ④ 안전 점검 | 이 스크립트에서 **파일 쓰기·삭제·외부 전송**이 없는지 줄마다 확인해 보기 |

## 4. ⑤ 내 말로 설명하기

"명령줄 인자로 CSV와 칸 이름을 받아 읽기만 하고, 합계·평균·상위 값을 계산해 표준 출력에 내보내는 스크립트입니다. 안내는 표준 오류로, 실패는 종료 코드 1로 알립니다."

> 고쳐 보기 ②~④의 결과는 이 쪽에서 실행하지 않았습니다. 짐작하고 직접 실행해 확인하세요.

## 👣 따라 하기

1. 스크립트가 **읽는 것·쓰는 것·보내는 것**을 각각 한 줄로 적어 봅니다.
2. `--json`으로 실행해 다른 프로그램에 이어 읽어 봅니다.
3. 로그가 표준 출력에 섞인 스크립트의 오류를 설명해 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `JSONDecodeError`가 난다 | JSON 앞뒤에 다른 글자가 **표준 출력**으로 나오지 않는지 확인합니다 |
| 결과가 안 나온다 | 인자 이름(`--input`, `--column`)과 파일 경로를 확인합니다 |

## ➡️ 다음 단계로

다음 장은 11장 'AI가 짠 코드 리뷰하기'입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 공식 문서 | [Agent Skills 개요(Claude Platform 문서)](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | 스킬 구조(SKILL.md 필수, name·description), 스크립트 실행 방식, 보안 안내 | 2026-12-25 확인. 페이지에 최종 수정일 표시 없음 |
| 공식 문서 | [Claude Code 스킬 문서](https://code.claude.com/docs/en/skills) | 스킬 폴더에 여러 파일을 둘 수 있음 | 2026-12-25 확인. 앞부분은 원문, 뒷부분은 요약본으로 읽음(❓ 일부 원문 대조 못함) |
| 공식 저장소 | [anthropics/skills](https://github.com/anthropics/skills) | 스킬 폴더 구성 예시, 데모·교육용 안내 | 2026-12-25 확인 |
| 직접 실행 | `code/10_*.py`, `code/10_errors_demo.sh`, `code/10_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 10-2. 명령줄 인자
- 10-3. 입력과 출력
- 11-1. AI에게 코드 부탁하기
- 00-2. 소스 리뷰로 읽는 법
