import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
from zipfile import BadZipFile, ZipFile


def update(rows, row, archive):
    name, runtime = row["name"], row["runtime"]
    if not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", name) or runtime not in {"Codex", "Claude Code"}:
        raise ValueError("invalid skill name or runtime")
    url = urlsplit(row["download"])
    pattern = r"/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/releases/download/[^/]+/[^/]+\.zip"
    if url.scheme != "https" or url.netloc != "github.com" or url.query or url.fragment or not re.fullmatch(pattern, url.path):
        raise ValueError("use a pinned GitHub release ZIP URL")
    if sha256(archive.read_bytes()).hexdigest() != row["sha256"]:
        raise ValueError("package SHA-256 does not match the trusted value")
    try:
        with ZipFile(archive) as package:
            if package.namelist().count(f"{name}/SKILL.md") != 1:
                raise ValueError("the archive must contain one SKILL.md for the requested skill")
    except BadZipFile as err:
        raise ValueError("expected a readable ZIP archive") from err
    seen = {(old["name"], old["runtime"]): dict(old) for old in rows}
    if len(seen) != len(rows):
        raise ValueError("catalog contains duplicate name-runtime pairs")
    seen[(name, runtime)] = seen.get((name, runtime), {}) | {key: row[key] for key in ("name", "runtime", "description", "download", "sha256")}
    return list(seen.values())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Preview a local skill catalog update")
    p.add_argument("inputs", nargs="*", type=Path)
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    if a.demo:
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "demo.zip"
            with ZipFile(archive, "w") as package:
                package.writestr("demo-skill/SKILL.md", "---\nname: demo-skill\ndescription: Synthetic registry fixture\n---\n")
            row = {"name": "demo-skill", "runtime": "Codex", "description": "Original", "download":
                   "https://github.com/example/example/releases/download/v1.0.0/demo.zip",
                   "sha256": sha256(archive.read_bytes()).hexdigest()}
            rows = update([], row, archive)
            assert len(update(rows, row | {"description": "Updated"}, archive)) == 1
            try:
                update(rows, row | {"sha256": "0" * 64}, archive)
            except ValueError:
                print("Registration, replacement, and checksum rejection verified")
            else:
                raise AssertionError("mismatch accepted")
    elif len(a.inputs) == 3:
        try:
            records, row = [json.loads(path.read_text(encoding="utf-8")) for path in a.inputs[:2]]
            print(json.dumps(update(records, row, a.inputs[2]), ensure_ascii=False, indent=2))
        except (OSError, KeyError, ValueError, TypeError) as err:
            p.error(str(err))
    else:
        p.error("supply catalog, row and archive or --demo")
