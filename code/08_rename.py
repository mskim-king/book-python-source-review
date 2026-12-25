# 파일 이름 일괄 정리: 먼저 미리 보기, --apply 를 붙이면 새 폴더에 "복사"합니다
import shutil
import sys
from pathlib import Path

from sandbox import make_inbox


def clean(name):
    path = Path(name)
    stem = path.stem.replace("(", "").replace(")", "").strip()
    stem = stem.replace(" ", "_").lower()
    return stem + path.suffix.lower()


inbox = make_inbox()
out = Path("practice_out") / "renamed"
plan = {}
for src in sorted(inbox.iterdir()):
    plan[src] = out / clean(src.name)

names = [dst.name for dst in plan.values()]
if len(names) != len(set(names)):
    print("이름이 겹칩니다. 중단합니다.")
    sys.exit(1)

apply = "--apply" in sys.argv
for src, dst in plan.items():
    print(("복사" if apply else "미리보기"), src.name, "→", dst.name)

if apply:
    out.mkdir(parents=True, exist_ok=True)
    for src, dst in plan.items():
        shutil.copy2(src, dst)
    print("완료:", len(list(out.iterdir())), "개 (원본", len(plan), "개는 그대로)")
else:
    print("실제로는 아무것도 바꾸지 않았습니다. 적용하려면 --apply")
