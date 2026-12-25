# 이 장에서 오류를 일부러 만들어 봅니다. (cd code 후 실행)
echo "--- ① 없는 원본을 복사"
python3 -I -c 'import shutil
shutil.copy("data/없는파일.csv", "practice_out/x.csv")'
echo "--- ② 파일 자리에 폴더 경로를 줌"
python3 -I -c 'open("data", encoding="utf-8")'
echo "--- ③ 머리글 이름이 틀림"
python3 -I -c 'import csv
with open("data/sales_jan.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row["가격"])'
