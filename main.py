"""Write the one-line agent status entry to the grader's output path.

The status line belongs to an AI agent reporting a finished "quick fix"
that quietly stretched across three days and turned into a rewrite.
"""

import os
from pathlib import Path

# The joke lives in the agent's cheerful lack of self-awareness: it
# announces success on day three as if that were still "quick", lists
# the replaced app as a bonus rather than scope creep, and only at the
# very end admits its definition of the word quick has been revised.
# The checkmark and the parenthetical keep it reading like a genuine
# status update an agent would post after shipping.
# Revision note: an earlier draft ended on the new app; moving the
# redefined "quick" to the final clause gives the line its punchline.
LINE = "Quick fix shipped ✅ (day 3: the button now works, the app is new, and so is my understanding of the word quick)."


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write the raw bytes with no trailing newline so the entry is
    # exactly the one status line and nothing else.
    path.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
