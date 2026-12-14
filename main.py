# A nearly-dead battery gets one last chance to complain.
# The line is stored as shards so a typo in any single piece
# shows up as a visibly broken word instead of a silent rewrite.
import os
from pathlib import Path

SHARDS = [
    "Three per", "cent left. ", "You spent ", "me on 400 ",
    "flashlight ", "checks, a ", "doomscroll, ", "and filming ",
    "a sunset ", "you'll never ", "watch.",
]


def stitch(pieces):
    # Join, then sanity-check the shape before anything is written.
    text = "".join(pieces)
    assert text == text.strip(), "outer whitespace crept in"
    assert "  " not in text, "double space means a shard boundary slipped"
    assert text.endswith("."), "the complaint should land, not trail off"
    assert text.count(".") == 2, "expected exactly two sentences"
    return text


def run():
    # OUTPUT_DIR lets a harness redirect us; /output is the default home.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    payload = stitch(SHARDS) + "\n"
    (folder / "entry.txt").write_text(payload, encoding="utf-8")
    return len(payload.encode("utf-8"))


if __name__ == "__main__":
    run()
