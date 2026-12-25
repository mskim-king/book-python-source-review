# 폴더 정리: 확장자별로 나눠 "복사"합니다 (미리 보기 먼저)
import shutil
import sys
from pathlib import Path

from sandbox import make_inbox

GROUPS = {".txt": "문서", ".md": "문서", ".csv": "표", ".png": "이미지"}

inbox = make_inbox()
out = Path("practice_out") / "sorted"
apply = "--apply" in sys.argv

counts = {}
for src in sorted(inbox.iterdir()):
    group = GROUPS.get(src.suffix.lower(), "기타")
    dst = out / group / src.name
    counts[group] = counts.get(group, 0) + 1
    print(("복사" if apply else "미리보기"), group, "←", src.name)
    if apply:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            print("  이미 있어서 건너뜀")
        else:
            shutil.copy2(src, dst)
print(counts)
