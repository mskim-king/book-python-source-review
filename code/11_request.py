# AI에게 코드를 시키는 요청 틀 (가상 업무 예시)
request = {
    "목적": "월별 매출 CSV에서 상품별 합계를 구하는 파이썬 스크립트",
    "입력": "data/monthly_sales.csv (칸: month, region, product, qty, amount)",
    "출력": "상품별 합계를 화면에 출력. 파일은 만들지 않기",
    "지켜야 할 것": [
        "표준 라이브러리만 사용",
        "원본 파일은 읽기만 하고 수정·삭제하지 않기",
        "인터넷 접속과 외부 프로그램 실행 없이",
        "키·비밀번호는 코드에 쓰지 않기",
    ],
    "설명 요청": "초보자가 읽을 수 있게 한 줄씩 주석을 달고, 위험할 수 있는 동작이 있으면 알려 주기",
}

for title, content in request.items():
    if isinstance(content, list):
        print(f"[{title}]")
        for item in content:
            print(" -", item)
    else:
        print(f"[{title}] {content}")
