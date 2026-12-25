# 이 장에서 오류를 일부러 만들어 봅니다. (cd code 후 실행)
echo "--- ① 빈 목록의 평균"
python3 -I -c 'import statistics
statistics.mean([])'
echo "--- ② 지난달이 0인데 증가율을 구함"
python3 -I -c 'print((100 - 0) / 0 * 100)'
echo "--- ③ CSV에서 읽은 글자를 그대로 더함"
python3 -I -c 'print(sum(["10", "20"]))'
