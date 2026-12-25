<!--
**상태**: 🔵 검토 중
**분류**: 01. 개발 환경 고르기와 이 책의 실습 환경
**태그**: #환경 #패키지
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

프로젝트마다 파이썬과 패키지를 따로 담는 **가상환경**을 만들고 켜는 법을 맛봅니다. 깊이 있는 관리는 12장에서 다룹니다.

![가상환경과 패키지 맛보기 4컷 만화](../assets/p01-6-comic-venv.png)

> ⚠️ 설치·도구 정보(✅)는 **공식 문서를 읽은 것**이며 날짜는 2026-12-25입니다. 저자는 Windows·macOS에서 직접 설치해 보지 못했고, 이 책의 예제는 `Python 3.13.18 · Linux (2026-12-25)`에서만 실행했습니다. 도구는 바뀌므로 **화면이 다르면 공식 안내를 따르세요.**

## 요약

- 공식 문서는 가상환경을 **특정 파이썬 버전과 추가 패키지를 담은 독립된 폴더**라고 설명합니다(✅).
- 만들기는 `python -m venv .venv`, 켜기는 Windows `.venv\Scripts\activate`, macOS·Linux `source .venv/bin/activate`입니다(✅ 문서 예는 `tutorial-env`).
- 패키지는 `python -m pip install ...`로 설치합니다(✅). 이 책의 02~09장은 **표준 라이브러리만** 쓰므로 지금은 필수가 아닙니다.

[TOC]

## 1. 왜 따로 담을까

![가상환경 순서](../assets/p01-6-flow-venv.png)

프로젝트마다 필요한 패키지와 버전이 다를 수 있어서, 문서는 프로젝트별 가상환경을 쓰라고 합니다(✅).

## 2. 만들고 켜고 끄기(공식 튜토리얼 기준)

| 하는 일 | Windows | macOS·Linux |
|---|---|---|
| 만들기 | `python -m venv .venv` | `python3 -m venv .venv` |
| 켜기 | `.venv\Scripts\activate` | `source .venv/bin/activate` |
| 끄기 | `deactivate` | `deactivate` |

(`.venv`는 폴더 이름이며 문서는 `tutorial-env`를 예로 들고 일반적으로 `.venv`를 많이 쓴다고 합니다.)

## 3. 패키지 설치와 목록

| 하는 일 | 명령(✅ 공식 튜토리얼) |
|---|---|
| 설치 | `python -m pip install 패키지이름` |
| 설치된 목록 | `python -m pip list` |
| 목록을 파일로 | `python -m pip freeze` 출력을 `requirements.txt`에 저장 |
| 파일로 한꺼번에 설치 | `python -m pip install -r requirements.txt` |

pip는 보통 파이썬과 함께 설치됩니다(✅ pip 안내). `python -m pip` 형식은 **지금 쓰는 파이썬의 pip**를 부른다는 점이 안전합니다(저자 설명).

## 4. 소스 리뷰: 가상환경 안인지 확인하기

```python
# 가상환경 안에서 실행 중인지 확인하기
import sys

in_venv = sys.prefix != sys.base_prefix
print("가상환경 안에서 실행 중:", in_venv)
```

| 줄 | 한 줄 해설 |
|---|---|
| `sys.prefix` | 지금 쓰는 파이썬의 설치 폴더입니다 |
| `sys.base_prefix` | 원래(기본) 파이썬의 설치 폴더입니다 |
| `!=` | 서로 **다르면** 참입니다. 가상환경 안이면 둘이 달라집니다 |

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
$ python code/01_venv_check.py   (가상환경 밖)
가상환경 안에서 실행 중: False

$ python -m venv .venv  →  .venv 의 파이썬으로 code/01_venv_check.py (가상환경 안)
가상환경 안에서 실행 중: True
```

가상환경 **밖**에서는 `False`, `python -m venv`로 만든 환경의 파이썬으로 실행하면 `True`가 나왔습니다.

## 5. 이 책에서는

02~09장은 표준 라이브러리만 쓰므로 **가상환경 없이도** 따라 할 수 있습니다. 외부 패키지가 필요한 쪽(09장의 분석 도구 등)에서는 가상환경을 권하고 설치 명령을 따로 설명합니다.

## 👣 따라 하기

1. 빈 폴더를 만들고 터미널을 그 폴더에서 엽니다.
2. `python -m venv .venv`로 가상환경을 만들어 켜고 끕니다.
3. 켠 상태에서 `code/01_venv_check.py`를 실행해 `True`가 나오는지 확인합니다.

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 켜기 명령이 안 먹힌다 | 운영체제별 명령이 다릅니다(표 참고). 쓰는 셸(bash, csh, fish)에 따라 스크립트가 다르다고 문서가 안내합니다(✅) |
| pip 명령이 없다고 나온다 | `python -m pip`로 시도합니다. 그래도 안 되면 `python -m ensurepip --upgrade`가 pip 문서에 안내됩니다(✅) |

## ➡️ 다음 단계로

회사 PC와 보안은 [01-7](01-7-work.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 공식 | [Python 튜토리얼: 가상 환경과 패키지](https://docs.python.org/3/tutorial/venv.html) | 만들기·켜기·pip·requirements | 2026-12-25 열람(문서 버전 3.15 표기) |
| 공식 | [pip 설치 안내](https://pip.pypa.io/en/stable/installation/) | pip 기본 설치 여부, python -m pip | 2026-12-25 열람 |
| 직접 실행 | `code/01_env_check.py`, `code/01_venv_check.py`, `code/01_errors_demo.sh`, `code/01_env_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25). Windows·macOS에서는 실행하지 못함 |
| 확인하지 못함 | Windows·macOS에서 직접 설치·실행한 결과, 회사별 보안 정책, 노트북 서비스에서 이 책 예제 실행 | - | 직접 해 보지 못함 |

## 관련 페이지

- 01-5. 편집기와 실행 방법 고르기
- 01-7. 회사 PC와 보안
- 12-2. 패키지와 requirements 정리
