# 내 환경 확인하기: 파이썬 버전과 운영체제를 화면에 보여 줍니다.
import platform
import sys

print("파이썬 버전:", platform.python_version())
print("운영체제:", platform.system())
print("실행 파일 위치가 있나요?:", bool(sys.executable))
