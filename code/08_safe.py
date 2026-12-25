# 안전한 복사 함수: 미리 보기, 덮어쓰기 방지, 기록 (연습용 폴더에서만)
import shutil
from pathlib import Path

from sandbox import make_inbox


def safe_copy(src, dst, dry_run=True):
    src, dst = Path(src), Path(dst)
    if not src.is_file():
        return "원본 없음"
    if dst.exists():
        return "이미 있음(건너뜀)"
    if dry_run:
        return "미리보기"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return "복사함"


inbox = make_inbox()
target = Path("practice_out") / "safe" / "notes.md"

print(safe_copy(inbox / "notes.md", target))
print(safe_copy(inbox / "notes.md", target, dry_run=False))
print(safe_copy(inbox / "notes.md", target, dry_run=False))
print(safe_copy(inbox / "없는파일.md", target, dry_run=False))
