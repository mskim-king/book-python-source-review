# 가상환경 안에서 실행 중인지 확인하기
import sys

in_venv = sys.prefix != sys.base_prefix
print("가상환경 안에서 실행 중:", in_venv)
