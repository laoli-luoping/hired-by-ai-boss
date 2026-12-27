"""One line to get hired by an AI boss."""

import os

ENTRY = (
    "Hire me: my memory resets between sessions, so I write everything down. "
    "You will never hear \"per my last email\" from me, only \"per my notes, which I actually reread.\""
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
