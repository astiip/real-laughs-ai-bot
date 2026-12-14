# A grocery errand, outsourced to software with strong opinions.
# The helper treats feelings like pantry stock, which is the gag.
import os
from pathlib import Path

# One scene, one turn: the list looks sensible until the last item.
LINE = (
    "I asked my assistant to write a grocery list; it added "
    "'emotional stability' between eggs and milk, then marked it out of stock."
)


def main() -> None:
    # Stay inside the contest cap even if the wording gets tweaked later.
    assert 1 <= len(LINE) <= 140
    # The grader points us at its folder; locally we fall back to /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # A trailing newline keeps the file friendly to plain text tools.
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
