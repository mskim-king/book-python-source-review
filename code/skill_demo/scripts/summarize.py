"""CSV 한 칸을 요약하는 연습용 스크립트 (가상 스킬 예시)"""
import argparse
import csv
import json
import statistics
import sys


def main():
    parser = argparse.ArgumentParser(description="CSV 한 칸 요약")
    parser.add_argument("--input", required=True, help="읽을 CSV 파일")
    parser.add_argument("--column", required=True, help="요약할 칸 이름")
    parser.add_argument("--top", type=int, default=3, help="보여 줄 큰 값 개수")
    parser.add_argument("--json", action="store_true", help="JSON으로 출력")
    args = parser.parse_args()

    print(f"읽는 중: {args.input}", file=sys.stderr)
    try:
        with open(args.input, encoding="utf-8", newline="") as f:
            values = [int(row[args.column]) for row in csv.DictReader(f)]
    except FileNotFoundError:
        print(f"오류: 파일이 없습니다: {args.input}", file=sys.stderr)
        sys.exit(1)
    except KeyError:
        print(f"오류: 칸 이름이 없습니다: {args.column}", file=sys.stderr)
        sys.exit(1)

    result = {
        "rows": len(values),
        "sum": sum(values),
        "mean": round(statistics.mean(values), 1),
        "max": max(values),
        "top": sorted(values, reverse=True)[: args.top],
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print(f"행 {result['rows']}개, 합계 {result['sum']:,}, 평균 {result['mean']:,}")
        print(f"최댓값 {result['max']:,}, 상위 {args.top}개 {result['top']}")


if __name__ == "__main__":
    main()
