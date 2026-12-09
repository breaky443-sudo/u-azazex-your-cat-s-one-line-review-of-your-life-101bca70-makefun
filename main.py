"""Your cat's one-line review of your life choices.

Writes the review to entry.txt in the grader's output directory
(1-199 characters, UTF-8, single line, 163 characters).
"""

import os
import tempfile

REVIEW = (
    "He works 14-hour days to afford a flat I already own and a "
    "girlfriend who sneezes at me, then wonders why I sit on his "
    "laptop: I'm the only promotion he's getting."
)

MIN_CHARS = 1
MAX_CHARS = 199


def _out_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return wanted.strip() or "/output"


def _save(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return path


def main():
    if not MIN_CHARS <= len(REVIEW) <= MAX_CHARS:
        raise SystemExit(f"review fails the 1-199 char gate ({len(REVIEW)} chars)")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise SystemExit("review must be a single line")
    print(_save(REVIEW, _out_dir()))


if __name__ == "__main__":
    main()
