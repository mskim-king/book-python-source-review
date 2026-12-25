# 초안과 고친 코드를 같은 입력으로 비교합니다 (가상 데이터)
import ai_average
import ai_average_fixed


def run(func, scores):
    try:
        return repr(func(scores))
    except Exception as e:
        return type(e).__name__


cases = {"정상 [80, 90, 100]": [80, 90, 100], "빈 목록 []": [], "글자 섞임 ['80', 90]": ["80", 90]}
print(f"{'입력':<22}{'초안':<22}{'고친 코드'}")
for title, scores in cases.items():
    print(f"{title:<22}{run(ai_average.average, scores):<22}{run(ai_average_fixed.average, scores)}")
