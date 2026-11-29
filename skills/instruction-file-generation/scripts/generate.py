import argparse
from pathlib import Path


def render(purpose, entry, checks, constraints):
    values = [purpose, entry, *checks, *constraints]
    if any(not value.strip() or "\n" in value or "\r" in value for value in values):
        raise ValueError("each field needs one nonempty line")
    lines = ["# Project instructions", "", purpose, "", "## Entry point", "", "    " + entry,
             "", "## Verification", ""]
    lines.extend("    " + item for item in checks)
    if constraints:
        lines.extend(["", "## Project constraints", "", *["- " + item for item in constraints]])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Generate a concise project instruction file")
    p.add_argument("--kind", choices=["AGENTS", "CLAUDE"], required=True)
    p.add_argument("--purpose", required=True)
    p.add_argument("--entry", required=True)
    p.add_argument("--check", required=True, action="append")
    p.add_argument("--constraint", default=[], action="append")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.name != a.kind + ".md":
        p.error("output name must match --kind")
    try:
        body = render(a.purpose, a.entry, a.check, a.constraint)
        with a.output.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(body)
    except (OSError, ValueError) as err:
        p.error(str(err))
