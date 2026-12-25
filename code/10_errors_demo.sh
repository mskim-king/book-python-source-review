# 이 장에서 오류를 일부러 만들어 봅니다. (cd code 후 실행)
echo '--- ① 없는 파일 이름을 줌'
python3 skill_demo/scripts/summarize.py --input data/없는파일.csv --column amount; echo "종료 코드: $?"
echo '--- ② 칸 이름이 틀림'
python3 skill_demo/scripts/summarize.py --input data/monthly_sales.csv --column 금액; echo "종료 코드: $?"
