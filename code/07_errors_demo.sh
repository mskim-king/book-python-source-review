# 이 장에서 오류를 일부러 만들어 봅니다. (cd code 후 실행)
echo "--- ① 겹친 함수 안에서 0으로 나눔"
python3 -I 07_trace_demo.py
echo "--- ② 오류가 나는 코드(소스 리뷰)"
python3 -I 07_review_bug.py
echo "--- ③ assert가 실패함"
python3 -I -c 'def add(a, b):
    return a - b
assert add(2, 3) == 5, "2+3은 5여야 합니다"'
