# 점검 후 고친 코드
def average(scores):
    """점수 목록의 평균을 돌려줍니다. 비어 있으면 None."""
    numbers = []
    for s in scores:
        if isinstance(s, bool) or not isinstance(s, (int, float)):
            raise TypeError(f"숫자가 아닌 값: {s!r}")
        numbers.append(s)
    if not numbers:
        return None
    return sum(numbers) / len(numbers)
