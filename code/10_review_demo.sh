# 소스 리뷰용: 로그가 결과에 섞이면 어떻게 되는지 봅니다. (cd code 후 실행)
echo '--- ① 고친 스킬 스크립트: 로그는 표준 오류, 결과는 표준 출력'
python3 skill_demo/scripts/summarize.py --input data/monthly_sales.csv --column amount --json 2>/dev/null \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["sum"])'
echo '--- ② 로그가 결과에 섞인 스크립트'
python3 10_review_bug.py | python3 -c 'import json,sys; print(json.load(sys.stdin)["sum"])'
