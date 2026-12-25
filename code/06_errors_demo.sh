# 이 장에서 자주 만나는 오류를 일부러 만들어 봅니다. (cd code 후 실행)
echo "--- ① 없는 파일을 읽음"
python3 -I -c 'open("data/없는파일.csv", encoding="utf-8")'
echo "--- ② 깨진 JSON을 읽음"
python3 -I -c 'import json
json.loads("{\"a\": 1,}")'
echo "--- ③ 쉼표가 든 숫자 글자를 정수로"
python3 -I -c 'int("1,200")'
