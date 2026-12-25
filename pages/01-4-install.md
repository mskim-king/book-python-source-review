<!--
**상태**: 🔵 검토 중
**분류**: 01. 개발 환경 고르기와 이 책의 실습 환경
**태그**: #환경 #설치
**작성일**: 2026-12-25
-->
> 📅 **최종 확인**: 2026-12-25

파이썬을 내 컴퓨터에 설치하고, 설치가 됐는지 확인합니다. 아래 설치 방법은 **Python 공식 문서가 안내하는 길**이며, 저자는 직접 설치해 보지 못했습니다.

![내 컴퓨터에 설치하기 4컷 만화](../assets/p01-4-comic-install.png)

> ⚠️ 설치·도구 정보(✅)는 **공식 문서를 읽은 것**이며 날짜는 2026-12-25입니다. 저자는 Windows·macOS에서 직접 설치해 보지 못했고, 이 책의 예제는 `Python 3.13.18 · Linux (2026-12-25)`에서만 실행했습니다. 도구는 바뀌므로 **화면이 다르면 공식 안내를 따르세요.**

## 요약

- Windows는 공식 문서가 **Python 설치 관리자(install manager)** 를 안내하고, macOS는 **python.org의 설치 파일(.pkg)** 을 안내합니다(✅).
- macOS 설치에는 **관리자 권한이 있는 계정**이 필요하다고 문서가 밝힙니다(✅).
- 설치 뒤에는 **버전을 확인**하고 `code/01_env_check.py`로 환경을 점검합니다.

[TOC]

## 1. 설치하기 전에 알아 둘 것

- 설치 파일은 **공식 내려받기 페이지**([python.org/downloads](https://www.python.org/downloads/))에서 받습니다. 다른 사이트의 설치 파일은 받지 마세요(저자 제안).
- 어디에 무엇이 설치되는지: **파이썬 프로그램(인터프리터)과 기본 도구(pip, IDLE 등)가 내 컴퓨터에 설치됩니다.** 설치 위치는 운영체제와 방법마다 다르므로 설치 화면의 안내를 읽으세요(Windows 설치 관리자의 정확한 위치는 문서에서 확인하지 못했습니다❓).

## 2. Windows

![Windows 설치 순서](../assets/p01-4-flow-install.png)

1. 공식 문서는 CPython 팀의 파이썬을 받으려면 **Python 설치 관리자**를 쓰라고 안내합니다. python.org의 내려받기 페이지 또는 Microsoft Store에서 받을 수 있습니다(✅).
2. Store를 쓴다면 문서의 안내는 "Install"을 누르고, 끝나면 **터미널을 열어 `python`을 입력**해 시작하는 것입니다(✅).
3. 실행 명령으로는 문서가 `python`을 권하고, 여러 버전을 쓰는 `py` 명령도 있다고 합니다(✅). VS Code 튜토리얼은 버전 확인에 `py -3 --version`을 안내합니다(✅).
4. **관리자 권한이 꼭 필요한지는 문서에서 확인하지 못했습니다(❓).** VS Code 튜토리얼은 관리자 권한이 없으면 Microsoft Store 설치를 안내합니다(✅).

## 3. macOS

1. 공식 문서는 새 버전마다 **macOS용 설치 파일(.pkg)** 이 만들어진다고 합니다. python.org에서 받아 실행합니다(✅).
2. 설치하는 macOS 계정에는 **관리자 권한이 필요**합니다(✅).
3. 설치가 끝나면 문서는 Applications의 `Python 3.x` 폴더 안 **`Install Certificates.command`를 더블클릭**하라고 안내합니다. "Successfully installed certifi"와 "update complete"가 보이면 끝입니다(✅).
4. 터미널에서 `python3`로 시작합니다(✅). Homebrew 등 다른 설치법도 문서에 소개되어 있고(✅ ActivePython·Anaconda·Homebrew·MacPorts), VS Code 튜토리얼은 Homebrew를 권합니다(✅). 이 책은 어느 쪽도 직접 해 보지 못했습니다.
5. 시스템에 들어 있는 `/usr/bin/python3`는 **수정하거나 지우지 마세요**(✅).

## 4. 설치 확인: 소스 리뷰

터미널에서 버전을 확인합니다.

| 운영체제 | 명령(공식 튜토리얼 기준) |
|---|---|
| Windows | `py -3 --version` |
| macOS·Linux | `python3 --version` |

그다음 `code/01_env_check.py`를 읽고 실행해 봅니다.

```python
# 내 환경 확인하기: 파이썬 버전과 운영체제를 화면에 보여 줍니다.
import platform
import sys

print("파이썬 버전:", platform.python_version())
print("운영체제:", platform.system())
print("실행 파일 위치가 있나요?:", bool(sys.executable))
```

| 줄 | 한 줄 해설 |
|---|---|
| `import platform` | 환경 정보를 알려 주는 표준 라이브러리를 가져옵니다 |
| `platform.python_version()` | 파이썬 **버전** 글자를 돌려줍니다 |
| `platform.system()` | 운영체제 이름(Windows, Darwin, Linux 등)을 돌려줍니다 |
| `bool(sys.executable)` | 실행 중인 파이썬 파일의 위치가 있는지 참/거짓으로 보여 줍니다 |

▶️ 실행함 (`Python 3.13.18 · Linux (2026-12-25)`)

```text
파이썬 버전: 3.13.18
운영체제: Linux
실행 파일 위치가 있나요?: True
```

내 컴퓨터의 결과는 **버전과 운영체제가 다를 수 있습니다.** 정상입니다.

## 👣 따라 하기

1. 공식 내려받기 페이지 또는 문서가 안내하는 방법으로 설치합니다.
2. 터미널을 새로 열어 버전을 확인합니다.
3. `code/01_env_check.py`를 실행해 결과를 적어 둡니다(01-3의 표와 비교).

## 🆘 막힐 때

| 증상 | 해 볼 것 |
|---|---|
| 설치했는데 명령이 안 먹힌다 | 설치 후 **터미널을 새로 엽니다.** VS Code 튜토리얼도 설치 후 새 터미널이 필요할 수 있다고 안내합니다(✅). 해결 순서는 01-8 |
| macOS에서 인터넷 연결 오류가 난다 | `Install Certificates.command`를 실행했는지 확인합니다(✅ 공식 안내) |

## ➡️ 다음 단계로

실행 방법과 편집기는 [01-5](01-5-run.md)입니다.

## 근거·출처

| 구분 | 출처 | 위치 | 비고 |
|---|---|---|---|
| 공식 | [Python 문서: Windows에서 파이썬 쓰기](https://docs.python.org/3/using/windows.html) | 설치 관리자, 실행 명령 | 2026-12-25 열람(문서 버전 3.15 표기) |
| 공식 | [Python 문서: macOS에서 파이썬 쓰기](https://docs.python.org/3/using/mac.html) | 설치 파일, 관리자 계정, 인증서 설치 | 2026-12-25 열람(문서 버전 3.15 표기) |
| 공식 | [python.org 내려받기](https://www.python.org/downloads/) | 최신 버전 표시, 운영체제 안내 | 2026-12-25 열람 |
| 공식 | [VS Code: Python 튜토리얼](https://code.visualstudio.com/docs/python/python-tutorial) | 준비물, 인터프리터 선택, 실행 | 2026-12-25 열람 |
| 직접 실행 | `code/01_env_check.py`, `code/01_venv_check.py`, `code/01_errors_demo.sh`, `code/01_env_result.txt` | 이 책 | Python 3.13.18 · Linux (2026-12-25). Windows·macOS에서는 실행하지 못함 |
| 확인하지 못함 | Windows·macOS에서 직접 설치·실행한 결과, 회사별 보안 정책, 노트북 서비스에서 이 책 예제 실행 | - | 직접 해 보지 못함 |

## 관련 페이지

- 01-3. 이 책의 실습 환경과 장별 사용 환경
- 01-5. 편집기와 실행 방법 고르기
- 01-8. 환경이 안 될 때
