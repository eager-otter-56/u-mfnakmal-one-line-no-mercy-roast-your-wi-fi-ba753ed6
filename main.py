#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — entry writer.

Writes the roast to $MAKEFUN_OUTPUT_DIR/entry.txt, gated to the
competition's 1-180 characters, exactly one line.
"""
import os
import stat

TEXT = "My Wi-Fi dropped twelve seconds into the interview, turning my career pivot into a high-five at a funeral."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(TEXT) <= 180, f"entry length {len(TEXT)} outside 1-180"
    assert "\n" not in TEXT, "entry must be a single line"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    # Read back and re-check the gate on the written file.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "written entry differs from the text"
    assert 1 <= len(written) <= 180, "written entry outside the gate"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
