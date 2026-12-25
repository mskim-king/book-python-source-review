# 환경 문제에서 자주 보는 메시지를 일부러 만들어 봅니다(가상 파일 이름 사용).
echo "--- ① 없는 파일을 실행"
python3 -I hello_nothing.py
echo "--- ② 따옴표를 닫지 않음"
python3 -I -c 'print("안녕'
echo "--- ③ 설치하지 않은 모듈을 가져옴"
python3 -I -c 'import not_installed_module'
