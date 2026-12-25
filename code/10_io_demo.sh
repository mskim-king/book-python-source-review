# 표준 입력·출력·오류와 종료 코드를 확인합니다. (cd code 후 실행)
echo '--- ① 정상: 결과(표준 출력)만 보기'
echo '{"numbers": [1, 2, 3]}' | python3 10_io.py 2>/dev/null; echo "종료 코드: $?"
echo '--- ② 정상: 로그(표준 오류)까지 함께 보기'
echo '{"numbers": [1, 2, 3]}' | python3 10_io.py 2>&1
echo '--- ③ 깨진 입력'
echo '{"numbers": [1, 2,}' | python3 10_io.py; echo "종료 코드: $?"
echo '--- ④ 결과를 다른 프로그램이 이어서 읽기'
echo '{"numbers": [4, 5]}' | python3 10_io.py 2>/dev/null | python3 -c 'import json,sys; print(json.load(sys.stdin)["sum"])'
