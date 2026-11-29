import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def receipt(root, spec):
    root = root.resolve(strict=True)
    relative = Path(spec["path"])
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("source must be project-relative")
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("use an ordinary source file")
    path = current.resolve(strict=True)
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError("source is outside the project or is not a file")
    data = path.read_bytes()
    if sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError("source revision mismatch")
    start, end = spec["start"], spec["end"]
    if type(start) is not int or type(end) is not int or not 0 <= start < end <= len(data):
        raise ValueError("invalid byte range")
    if not isinstance(spec["task_id"], str) or not spec["task_id"].strip():
        raise ValueError("task ID is required")
    return {"task_id": spec["task_id"], "path": relative.as_posix(), "start": start, "end": end,
            "source_sha256": spec["sha256"], "passage_sha256": sha256(data[start:end]).hexdigest()}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Verify a local source selection")
    p.add_argument("root", nargs="?", type=Path)
    p.add_argument("selection", nargs="?", type=Path)
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    if a.demo:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = b"alpha\nbeta\n"
            (root / "example.txt").write_bytes(source)
            spec = {"task_id": "example", "path": "example.txt", "sha256": sha256(source).hexdigest(), "start": 6, "end": 10}
            assert receipt(root, spec)["passage_sha256"] == sha256(b"beta").hexdigest()
            try:
                receipt(root, spec | {"end": 200})
            except ValueError:
                print("Verified byte selection and rejected an invalid range")
            else:
                raise AssertionError("invalid range accepted")
    elif a.root and a.selection:
        try:
            print(json.dumps(receipt(a.root, json.loads(a.selection.read_text(encoding="utf-8")))))
        except (OSError, ValueError, KeyError, TypeError) as err:
            p.error(str(err))
    else:
        p.error("supply root and selection or --demo")
