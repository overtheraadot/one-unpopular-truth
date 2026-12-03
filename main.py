#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry (program/v1).

Writes exactly one line to entry.txt: a brutally honest, slightly
unpopular truth about everyday life that people quietly agree with.
Pure Python standard library, no network, no reads outside this
repository, fully deterministic — two runs produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "Your screen time report is the only honest performance review "
    "you'll ever get."
)


def output_dir() -> Path:
    """Honour $MAKEFUN_OUTPUT_DIR, fall back to /output, then ./out."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./out")


def main() -> None:
    # Gate the judge enforces: 1-200 chars, one sentence, no blank text.
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 chars"
    assert "\n" not in LINE, "LINE must be a single line"
    assert LINE.strip() == LINE and LINE, "LINE must not be blank/padded"
    assert LINE.endswith(".") and LINE.count(".") == 1, (
        "LINE must be exactly one sentence"
    )
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
