# 에러 메시지(트레이스백)를 읽는 연습: 일부러 오류를 냅니다
def ratio(a, b):
    return a / b


def report(values):
    result = []
    for v in values:
        result.append(ratio(100, v))
    return result


print("시작")
print(report([5, 0, 2]))
print("끝")
