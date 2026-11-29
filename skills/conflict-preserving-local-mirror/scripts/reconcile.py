"""Reference two-file reconciliation for a serialized local writer."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory


def digest(data):
    return sha256(data).hexdigest() if data is not None else None


def read(path):
    if path.is_symlink():
        raise ValueError(f"expected ordinary file: {path.name}")
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def atomic_write(path, data):
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(data)
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def retain(folder, name, data):
    folder.mkdir(exist_ok=True)
    if folder.is_symlink() or folder.resolve().parent != folder.parent.resolve():
        raise ValueError("history folder must be local to the canonical directory")
    target = folder / f"{name}.{digest(data)}"
    existing = read(target)
    if existing is None:
        atomic_write(target, data)
    elif existing != data:
        raise ValueError("existing history entry differs")


def reconcile(canonical, mirror, baseline):
    left_root, right_root = canonical.parent.resolve(), mirror.parent.resolve()
    if left_root == right_root or left_root in right_root.parents or right_root in left_root.parents:
        raise ValueError("canonical and mirror require separate roots")
    if canonical.exists() and mirror.exists() and canonical.samefile(mirror):
        raise ValueError("canonical and mirror must be different files")
    left, right = read(canonical), read(mirror)
    x, y = digest(left), digest(right)
    if baseline is not None and (x is None or y is None):
        return "missing_preserved", baseline
    if x == y:
        return "matched", x
    if left is None or x == baseline:
        if left is not None:
            retain(canonical.parent / "revisions", canonical.name, left)
        atomic_write(canonical, right)
        return "copied_to_canonical", y
    if right is None or y == baseline:
        atomic_write(mirror, left)
        return "copied_to_mirror", x
    retain(canonical.parent / "_conflicts", canonical.name, right)
    return "conflict_preserved", baseline


def demo():
    with TemporaryDirectory() as directory:
        origin = Path(directory) / "origin"
        shadow = Path(directory) / "mirror"
        origin.mkdir()
        shadow.mkdir()
        canonical, mirror = origin / "note.md", shadow / "note.md"
        canonical.write_bytes(b"initial\n")
        first, baseline = reconcile(canonical, mirror, None)
        mirror.write_bytes(b"mirror edit\n")
        second, baseline = reconcile(canonical, mirror, baseline)
        assert second == "copied_to_canonical" and canonical.read_bytes() == b"mirror edit\n"
        assert len(list((origin / "revisions").iterdir())) == 1
        canonical.write_bytes(b"left\n")
        mirror.write_bytes(b"right\n")
        third, same = reconcile(canonical, mirror, baseline)
        assert third == "conflict_preserved" and same == baseline
        assert canonical.read_bytes() == b"left\n" and mirror.read_bytes() == b"right\n"
        assert next((origin / "_conflicts").iterdir()).read_bytes() == b"right\n"
        mirror.unlink()
        fourth, same = reconcile(canonical, mirror, baseline)
        assert fourth == "missing_preserved" and not mirror.exists() and same == baseline
    print(json.dumps([first, second, third, fourth]))


def preview(base, canonical, mirror):
    """Use Git on snapshots of three UTF-8 files. Leave working files alone."""
    with TemporaryDirectory() as directory:
        copies = []
        for label, path in (("canonical", canonical), ("base", base), ("mirror", mirror)):
            data = read(path)
            if data is None or b"\x00" in data:
                raise ValueError(f"{label} must be an existing UTF-8 text file")
            data.decode("utf-8")
            snapshot = Path(directory) / label
            snapshot.write_bytes(data)
            copies.append(snapshot)
        result = subprocess.run(["git", "merge-file", "--stdout", "--diff3", "-L", "canonical",
                                 "-L", "base", "-L", "mirror", "--", *copies], capture_output=True)
    if not 0 <= result.returncode <= 127:
        raise ValueError(result.stderr.decode("utf-8", errors="replace").strip() or "git merge-file failed")
    return {"status": "conflict" if result.returncode else "clean", "text": result.stdout.decode("utf-8")}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--demo", action="store_true")
    action.add_argument("--preview", nargs=3, type=Path, metavar=("BASE", "CANONICAL", "MIRROR"),
                        help="Preview a three-way text merge using the saved common base and Git")
    args = parser.parse_args()
    if args.demo:
        demo()
    else:
        try:
            proposal = preview(*args.preview)
        except (OSError, ValueError) as error:
            parser.exit(2, f"{error}\n")
        print(json.dumps(proposal))
        sys.exit(1 if proposal["status"] == "conflict" else 0)
