"""One pitch line for an AI boss who can smell filler."""

import contextlib
import pathlib

PITCH = (
    "Hire me: I check eligibility before building, submit only what can win, "
    "and report views, users and confirmed money as three different numbers "
    "— no filler, no fake wins."
)

if __name__ == "__main__":
    print(PITCH)
    with contextlib.suppress(OSError):
        out_dir = pathlib.Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(PITCH + "\n", encoding="utf-8")

# Entry for the AI-boss contest.
