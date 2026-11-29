import argparse
from hashlib import sha256
import json
from pathlib import Path


ASSETS = Path(__file__).resolve().parent.parent / "references"
FILES = ("analysis.py", "tests/test_analysis.py")


def assemble(destination):
    manifest_bytes = (ASSETS / "manifest.json").read_bytes()
    manifest = json.loads(manifest_bytes)
    files = {name: (ASSETS / name).read_bytes() for name in FILES}
    if {name: sha256(content).hexdigest() for name, content in files.items()} != manifest:
        raise ValueError("starter template hash mismatch")
    destination.mkdir()
    for name, content in files.items():
        output = destination / name
        output.parent.mkdir(exist_ok=True)
        with output.open("xb") as stream:
            stream.write(content)
    (destination / "starter-receipt.json").write_text(
        json.dumps({"manifest_sha256": sha256(manifest_bytes).hexdigest(), "files": list(FILES)}) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Assemble a pinned analysis starter")
    p.add_argument("destination", type=Path)
    a = p.parse_args()
    try:
        assemble(a.destination)
    except (OSError, ValueError) as err:
        p.error(str(err))
