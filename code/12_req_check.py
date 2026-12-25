# requirements.txt 한 줄씩 읽고, 지금 파이썬에 설치되어 있는지 확인합니다 (설치는 하지 않습니다)
from importlib import metadata
from pathlib import Path

for line in Path("data/requirements_sample.txt").read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    name, _, wanted = line.partition("==")
    try:
        installed = metadata.version(name)
    except metadata.PackageNotFoundError:
        print(f"{name}: 설치 안 됨 (원하는 버전 {wanted})")
        continue
    status = "같음" if installed == wanted else "다름"
    print(f"{name}: 설치된 버전 {installed}, 원하는 버전 {wanted} → {status}")
