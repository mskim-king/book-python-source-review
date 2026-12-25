# 명령줄 인자: argparse (연습)
import argparse

parser = argparse.ArgumentParser(description="인사 만들기 (연습)")
parser.add_argument("name", help="인사할 이름")
parser.add_argument("--times", type=int, default=1, help="반복 횟수")
parser.add_argument("--shout", action="store_true", help="느낌표를 붙임")
args = parser.parse_args()

for _ in range(args.times):
    text = f"안녕하세요, {args.name}님"
    print(text + ("!" if args.shout else ""))
