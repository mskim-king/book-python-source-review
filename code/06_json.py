# JSON 파일 읽고 쓰기 (가상 데이터)
import json
from pathlib import Path

out = Path("practice_out")
out.mkdir(exist_ok=True)
settings = {"title": "월간 보고", "months": [1, 2], "ok": True, "memo": None}

with open(out / "settings.json", "w", encoding="utf-8") as f:
    json.dump(settings, f, ensure_ascii=False, indent=2)
print((out / "settings.json").read_text(encoding="utf-8"))

with open(out / "settings.json", encoding="utf-8") as f:
    back = json.load(f)
print(back["months"], type(back["ok"]), back["memo"])
