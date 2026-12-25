---
name: monthly-sales-summary
description: 월별 매출 CSV의 한 칸(예: amount)을 읽어 합계·평균·최댓값·상위 값을 요약합니다. 가상 연습용 스킬 예시입니다.
---

# 월별 매출 요약 (연습용 예시)

사용자가 CSV 파일과 요약할 칸 이름을 알려 주면 `scripts/summarize.py`를 실행하고, 출력된 결과를 읽기 쉽게 정리해 보여 줍니다.

## 실행 방법

    python scripts/summarize.py --input <CSV 경로> --column <칸 이름> --top 3

- 결과를 JSON으로 받으려면 `--json`을 더합니다.
- 원본 파일은 읽기만 하며 수정하지 않습니다.
