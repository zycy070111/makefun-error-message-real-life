"""Entry for make.fun: Funniest Error Message for Real Life Wins.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

TEXT = 'ERR_ALARM_0600: Your alarm clock overslept, so your morning meeting started without you and your coffee filed for emotional damages.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 180, f"entry is {len(TEXT)} chars, limit 180"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
