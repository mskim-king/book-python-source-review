"""연습용 가짜 파일 폴더를 만드는 도우미 (practice_out/inbox 에만 만듭니다)"""
from pathlib import Path

NAMES = [
    "Report 최종 (1).txt",
    "Report 최종.txt",
    "report FINAL.txt",
    "메모 .txt",
    "photo 01.png",
    "photo 02.png",
    "sales Jan.csv",
    "notes.md",
]


def make_inbox():
    inbox = Path("practice_out") / "inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    for name in NAMES:
        (inbox / name).write_text("연습용 가짜 내용: " + name + "\n", encoding="utf-8")
    return inbox
