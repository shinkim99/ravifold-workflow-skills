import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def build(output):
    output = output.resolve()
    output.mkdir()
    entry = Path(__file__).resolve().parent.parent / "references" / "desktop_demo.py"
    name = "ravifold-demo"
    subprocess.run([sys.executable, "-m", "PyInstaller", "--onefile", "--name", name, "--distpath", str(output / "dist"),
                    "--workpath", str(output / "build"), "--specpath", str(output), str(entry)],
                   cwd=output, check=True)
    exe = output / "dist" / (name + (".exe" if sys.platform == "win32" else ""))
    run = subprocess.run([str(exe), "--temperature", "0", "--temperature", "20"], cwd=output, check=True,
                         capture_output=True, text=True, timeout=40)
    if json.loads(run.stdout) != {"count": 2, "mean": 10.0}:
        raise RuntimeError("packaged executable returned unexpected output")
    return {"artifact": exe.name, "sha256": sha256(exe.read_bytes()).hexdigest(), "bytes": exe.stat().st_size,
            "normal_entrypoint_verified": True}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Build and test a packaged example")
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    print(json.dumps(build(a.output)))
