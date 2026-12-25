<!--
**상태**: 🔵 검토 중
**분류**: 06. 파일과 데이터
**태그**: #파일 #JSON
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

04-4에서 본 JSON을 이번에는 **파일**로 저장하고 읽습니다. 설정, 목록, 서비스에서 받은 자료를 보관할 때 자주 씁니다(가상 데이터).

![JSON 다루기 4컷 만화](../assets/p06-3-comic-json.png)

> ⚠️ 이 쪽의 결과(▶️)는 모두 `Python 3.13.18 · Linux (2026-12-25)`에서 직접 실행한 출력입니다. 다른 버전에서 같은지, 오류 메시지 모양이 같은지는 확인하지 못했습니다.

## 요약

- `json.dump(자료, f)`는 자료를 **파일로 쓰고**, `json.load(f)`는 **파일에서 읽습니다**.
- `ensure_ascii=False`는 한글을 그대로, `indent=2`는 사람이 읽기 좋게 들여씁니다.
- 파이썬 `True`·`None`은 JSON에서 `true`·`null`로 적히고, 읽으면 다시 돌아옵니다.

[TOC]

## 1. 코드 읽기

`code/06_json.py`입니다. `code` 폴더로 이동(`cd code`)한 뒤 실행했습니다. 연습 결과 파일은 모두 `practice_out` 폴더에만 만들어집니다.

```python
# JSON 파일 읽고 쓰기 (가상 데이터)
import json
from pathlib import Path

out = Path("practice_out")
out.mkdir(exist_ok=True)
settings = {"title": "월간 보고", "months": [1, 2], "ok": True, "memo": None}

with open(out / "settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, ensure_ascii=False, indent=2)
print((out / "settings.json").read_text(encoding="utf-8"))

with open(out / "settings.json", encoding="utf-8") as f:
    back = json.load(f)
print(back["months"], type(back["ok"]), back["memo"])
```

| 줄 | 코드 | 한 줄 해설 |
|---|---|---|
| 7 | `settings = {...}` | 글자·리스트·참/거짓·`None`이 섞인 딕셔너리입니다 |
| 9~10 | `json.dump(settings, f, ...)` | 자료를 **파일에 적습니다**(`dumps`는 글자로, `dump`는 파일로) |
| 11 | `read_text(...)` | 적힌 모양을 그대로 보여 줍니다 |
| 14~15 | `json.load(f)` | 파일을 읽어 **다시 자료로** 바꿉니다(`loads`는 글자에서) |
| 16 | `type(back["ok"])` | `true`가 파이썬 `bool`로 돌아왔는지 확인합니다 |

![JSON 저장과 읽기](../assets/p06-3-cards-json.png)

## 2. 결과 보기

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python 06_json.py
{
  "title": "월간 보고",
  "months": [
    1,
    2
  ],
  "ok": true,
  "memo": null
}
[1, 2] <class 'bool'> None
```

| 파이썬 | JSON 파일 |
|---|---|
| `True` | `true` |
| `None` | `null` |
| 리스트 `[1, 2]` | 배열 `[1, 2]` |
| 딕셔너리 | 객체 `{ ... }` |

## 3. 자주 나는 오류

▶️ 실행함

```text
--- ② 깨진 JSON을 읽음
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    json.loads("{\"a\": 1,}")
    ~~~~~~~~~~^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/usr/local/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/json/decoder.py", line 361, in raw_decode
    obj, end = self.scan_once(s, idx)
               ~~~~~~~~~~~~~~^^^^^^^^
json.decoder.JSONDecodeError: Illegal trailing comma before end of object: line 1 column 8 (char 7)
```

마지막 항목 뒤의 쉼표는 JSON에서 **허용되지 않습니다**(`JSONDecodeError`). 메시지의 `line 1 column 8` 처럼 **위치**를 보고 그 근처를 찾습니다. 사람이 손으로 고친 JSON에서 자주 생깁니다.

## 4. 고쳐 보기

| 해 볼 것 | 짐작해 보기 |
|---|---|
| `indent=2`를 지우면 | 한 줄로 길게 저장될 것 |
| `settings["months"].append(3)` 후 다시 저장 | 파일에 3이 더해질 것 |
| `ensure_ascii=False`를 지우면 | 한글이 `\u`로 시작하는 기호로 바뀔 것 |

## 👣 따라 하기

1. `True`가 파일에서 `true`가 되는 것을 눈으로 확인합니다.
2. 실행해 읽어 온 값의 종류를 확인합니다.
3. 일부러 쉼표를 하나 더 넣어 `JSONDecodeError`를 읽어 봅니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| `JSONDecodeError`가 난다 | 쉼표, 따옴표(JSON은 큰따옴표만), 괄호 짝을 확인합니다 |
| 한글이 `\u…`로 보인다 | `ensure_ascii=False`를 쓰세요 |

## ➡️ 다음 단계로

파일을 찾는 법은 [06-4](06-4-path.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 직접 실행 | `code/06_*.py`, `code/06_errors_demo.sh`, `code/06_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25)에서만 실행. 데이터는 가상 |
| 저자 설명 | 문법 설명과 한 줄 해설 | 이 책 | 동작은 위 실행 결과로 확인했고, 공식 문서 본문과는 대조하지 않았습니다 |

## 관련 페이지

- 04-4. 중첩 자료 읽기: JSON 모양
- 06-2. CSV 읽고 쓰기
- 10-3. 입력과 출력 다루기
