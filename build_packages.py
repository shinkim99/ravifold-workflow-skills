"""Build one ZIP per skill and a detached SHA-256 manifest."""

from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent


def skill_files(skill):
    for path in sorted(skill.rglob("*")):
        relative = path.relative_to(skill)
        if any(part.startswith(".") or part == "__pycache__" for part in relative.parts):
            continue
        if path.is_symlink():
            raise ValueError(f"symbolic link in skill: {relative}")
        if path.is_file():
            yield path


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    manifest = []
    for skill in sorted((ROOT / "skills").iterdir()):
        if not (skill / "SKILL.md").is_file():
            continue
        package = output / f"{skill.name}.zip"
        with ZipFile(package, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
            for path in skill_files(skill):
                entry = ZipInfo(path.relative_to(skill.parent).as_posix(), date_time=(2026, 11, 29, 0, 0, 0))
                entry.compress_type = ZIP_DEFLATED
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
        manifest.append(f"{sha256(package.read_bytes()).hexdigest()}  {package.name}")
    (output / "SHA256SUMS.txt").write_bytes(("\n".join(manifest) + "\n").encode("ascii"))


if __name__ == "__main__":
    build(ROOT / "dist")
