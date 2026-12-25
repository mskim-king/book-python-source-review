<!--
**상태**: 🔵 검토 중
**분류**: 05. 함수와 모듈
**태그**: #함수
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

함수 **안에서 만든 이름은 함수 안에서만** 보입니다. 이 규칙(범위)을 모르면 `NameError`나 `UnboundLocalError`를 만납니다. 원리와 안전한 습관을 함께 봅니다.

![변수의 범위와 흔한 실수 4컷 만화](../assets/p05-4-comic-scope.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- 함수 안에서 `count = 1`처럼 담으면 **함수 안에서만 쓰는 새 이름**입니다. 밖의 `count`는 그대로입니다.
- 함수 안에서 밖의 이름을 **읽기만** 하면 됩니다. **바꾸려면** `global`이 필요하지만 되도록 쓰지 않습니다.
- 안전한 습관: **값은 인자로 넣고 결과는 `return`으로 받습니다**(저자 제안).

[TOC]

## 1. 코드 읽기

`code/05_scope.py`입니다.

```python
# 변수의 범위
count = 0


def add_one():
    count = 1
    return count


print(add_one(), count)


def read_outer():
    return count + 10


print(read_outer())


def change_outer():
    global count
    count = count + 1


change_outer()
print(count)
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 2 | `count = 0` | 함수 **밖**의 이름(바깥 `count`)입니다 |
| 5 | `count = 1` | 함수 안에서 담으면 **안에서만 쓰는 새 이름**이 생깁니다 |
| 9 | `print(add_one(), count)` | 함수는 1을 돌려주고, 바깥 `count`는 **0 그대로**입니다 |
| 12 | `return count + 10` | 안에서 바깥 이름을 **읽기만** 합니다 |
| 19 | `global count` | 이 함수 안의 `count`는 **바깥 것을 가리킨다**는 선언입니다 |
| 20~21 | `count = count + 1` 후 호출 | 바깥 `count`가 0에서 1로 바뀝니다 |

![안과 밖의 이름](../assets/p05-4-cards-scope.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
1 0
10
1
```

`1 0`은 함수 안의 `count`(1)와 바깥 `count`(0)가 **서로 다른 이름표**임을 보여 줍니다.

## 3. 자주 나는 오류

▶️ 실행함

```text
--- ② 함수 안의 이름을 밖에서 씀
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    print(inner)
          ^^^^^
NameError: name 'inner' is not defined. Did you mean: 'iter'?
```

`inner`는 함수 안에서만 존재하므로 밖에서는 `NameError`입니다.

▶️ 실행함

```text
--- ③ 값을 바꾸려다 이름이 꼬임
Traceback (most recent call last):
  File "<string>", line 4, in <module>
    f()
    ~^^
  File "<string>", line 3, in f
    n = n + 1
        ^
UnboundLocalError: cannot access local variable 'n' where it is not associated with a value
```

`n = n + 1`에서 `n`을 **담으려는** 순간 파이썬은 `n`을 함수 **안의 새 이름**으로 보는데, 오른쪽의 `n`은 아직 값이 없습니다. 밖의 값을 바꾸고 싶다면 **인자로 받아 `return`으로 돌려주세요**:

```python
def add_one(n):
    return n + 1
```

(위 짧은 예는 설명용이며 이 쪽에서 따로 실행하지 않았습니다.)

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `change_outer`의 `global count`를 지우면 | `UnboundLocalError`가 날 것 |
| `add_one(5)`처럼 인자를 받도록 고쳐 보기 | 밖의 값에 의존하지 않아 이해하기 쉬워짐 |
| 함수 이름과 같은 이름의 변수를 만들면 | 헷갈릴 수 있으니 피합니다 |

## 👣 따라 하기

1. `count`가 몇 개의 이름표인지(안/밖) 그려 봅니다.
2. 실행해 `1 0`이 나오는 이유를 설명합니다.
3. `global`을 쓰는 함수를 인자와 `return`을 쓰는 함수로 바꿔 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `UnboundLocalError`가 난다 | 함수 안에서 담으려는 이름이 밖의 값을 읽고 있지 않은지 확인합니다. 인자로 받으세요 |
| 밖의 값이 안 바뀐다 | 함수 안의 담기는 새 이름을 만듭니다. `return`으로 돌려받아 밖에서 담으세요 |

## ➡️ 다음 단계로

이 장의 마무리 소스 리뷰는 [05-5](05-5-review.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/05_*.py`, `code/05_errors_demo.sh`, `code/05_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 05-1. 함수 만들기
- 05-2. 인자와 반환값
- 07-1. 에러 메시지 읽는 법
