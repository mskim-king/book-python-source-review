# 명령줄 인자를 여러 방식으로 줘 봅니다. (cd code 후 실행)
echo '--- ① 기본'; python3 10_cli.py 민수
echo '--- ② 옵션'; python3 10_cli.py 민수 --times 2 --shout
echo '--- ③ 도움말'; python3 10_cli.py --help
echo '--- ④ 필수 인자 빠짐'; python3 10_cli.py; echo "종료 코드: $?"
echo '--- ⑤ 숫자가 아닌 값'; python3 10_cli.py 민수 --times abc; echo "종료 코드: $?"
