#!/usr/bin/env python3
"""Update the README TODO section based on the main-to-dev TODO changes."""
import re
from pathlib import Path


def main():
    readme = Path("README.md")
    text = readme.read_text(encoding="utf-8")
    lines = text.split("\n")
    pattern = re.compile(r"^- \[ \] \*\*(.+?):(\d+)\*\* - (.*)$")

    remove = set()
    updates = {}

    # luffy/deepscaler/utils.py: implemented OpenAI API client initialization,
    # authentication, retry logic, error handling and response parsing.
    for line_number in range(45, 50):
        remove.add(("luffy/deepscaler/utils.py", line_number))
    updates[("luffy/deepscaler/utils.py", 50)] = 45
    updates[("luffy/deepscaler/utils.py", 51)] = 46
    updates[("luffy/deepscaler/utils.py", 52)] = 47
    for line_number in range(88, 96):
        updates[("luffy/deepscaler/utils.py", line_number)] = line_number + 19

    # luffy/verl/verl/protocol.py: implemented fold_batch_dim and
    # unfold_batch_dim, keeping only optimization TODO items.
    for line_number in (114, 115, 116, 131, 132, 134):
        remove.add(("luffy/verl/verl/protocol.py", line_number))
    updates[("luffy/verl/verl/protocol.py", 117)] = 114
    updates[("luffy/verl/verl/protocol.py", 118)] = 115
    updates[("luffy/verl/verl/protocol.py", 133)] = 136
    updates[("luffy/verl/verl/protocol.py", 135)] = 137
    updates[("luffy/verl/verl/protocol.py", 156)] = 169
    updates[("luffy/verl/verl/protocol.py", 252)] = 265
    updates[("luffy/verl/verl/protocol.py", 338)] = 351

    new_lines = []
    for line in lines:
        match = pattern.match(line)
        if match:
            path, line_number, description = match.group(1), int(match.group(2)), match.group(3)
            key = (path, line_number)
            if key in remove:
                continue
            if key in updates:
                line_number = updates[key]
                line = f"- [ ] **{path}:{line_number}** - {description}"
        new_lines.append(line)

    readme.write_text("\n".join(new_lines), encoding="utf-8")


if __name__ == "__main__":
    main()
