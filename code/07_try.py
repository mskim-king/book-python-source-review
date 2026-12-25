# try·except로 막기 (가상 데이터)
def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None


print(to_int("42"), to_int("abc"))

try:
    print(10 / 0)
except ZeroDivisionError:
    print("0으로는 나눌 수 없습니다")

try:
    open("data/없는파일.csv", encoding="utf-8")
except FileNotFoundError as e:
    print("파일 없음:", e)
else:
    print("잘 열렸습니다")
finally:
    print("정리 끝")

for text in ["7", "x", "9"]:
    value = to_int(text)
    if value is None:
        print(text, "→ 건너뜀")
    else:
        print(text, "→", value)
