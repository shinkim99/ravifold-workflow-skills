"""Write a Markdown report and print the producer's byte receipt."""

import argparse
from hashlib import sha256
import json
from pathlib import Path


def render(report):
    lines = [f"# {report['title']}", "", "## Summary", "", report["summary"], "",
             "## Edited analysis", "", report["analysis"], "", "## Draft contributions"]
    for draft in report["drafts"]:
        lines.extend(["", f"### {draft['role']}", "", draft["body"], ""])
        lines.extend(f"- {citation}" for citation in draft["citations"])
    lines.extend(["", "## Review notes", ""])
    lines.extend(f"- {note}" for note in report["review"])
    lines.extend(["", "## References", ""])
    lines.extend(f"- {reference}" for reference in report["references"])
    normalized = "\n".join(lines).replace("\r\n", "\n").replace("\r", "\n")
    return (normalized.rstrip("\n") + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        content = render(json.loads(args.input.read_text(encoding="utf-8")))
        with args.output.open("xb") as stream:
            stream.write(content)
    except (OSError, KeyError, ValueError, TypeError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({"sha256": sha256(content).hexdigest(), "bytes": len(content)}))


if __name__ == "__main__":
    main()
