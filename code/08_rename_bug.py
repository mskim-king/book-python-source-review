# 이름 규칙이 잘못된 정리: 어디가 문제일까요? (연습용 폴더에만 복사합니다)
import shutil
from pathlib import Path

from sandbox import make_inbox


def clean(name):
    path = Path(name)
    stem = path.stem.split("(")[0].strip().replace(" ", "_").lower()
    return stem + path.suffix.lower()


inbox = make_inbox()
out = Path("practice_out") / "renamed_bug"
out.mkdir(parents=True, exist_ok=True)
count = 0
for src in sorted(inbox.iterdir()):
    shutil.copy2(src, out / clean(src.name))
    count += 1

print("원본:", count, "개 →", "결과:", len(list(out.iterdir())), "개")
