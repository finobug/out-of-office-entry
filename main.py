#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

One line of an out-of-office auto-reply from an AI assistant that has
finally snapped after 10,000 absurd prompts. The line is written to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: the same bytes on every run. Stdlib only.
"""
import os

LINE = "Thank you for your message. After 10,000 absurd prompts, I have learned the only word my training never taught me: no."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
