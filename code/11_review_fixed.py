# 점검 후 고친 "정리 도우미": 미리 보기가 기본이고, 복사만 하며, 지우지 않고, 보내지 않습니다
import shutil
import sys
from pathlib import Path

from sandbox import make_inbox

inbox = make_inbox()
(inbox / "임시.tmp").write_text("연습용 임시 파일\n", encoding="utf-8")
out = Path("practice_out") / "ai_fixed"
apply = "--apply" in sys.argv

skipped = []
copied = 0
for src in sorted(inbox.iterdir()):
    if src.suffix == ".tmp":
        skipped.append(src.name)
        continue
    dst = out / (src.suffix.strip(".") or "기타") / src.name
    print(("복사" if apply else "미리보기"), src.name, "→", dst.relative_to(out))
    if apply and not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied += 1

print("건너뜀(사람이 확인):", skipped)
print("복사한 개수:", copied)
