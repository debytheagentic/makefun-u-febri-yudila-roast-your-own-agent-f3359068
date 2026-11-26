"""Write the make.fun roast entry to $OUTPUT_DIR/entry.txt."""

import os

# Final: dropped the setup clause; the summarize-then-ask-to-read order and
# the last-word payoff carry the joke on their own, at fewer bytes.
ENTRY = "My agent summarized the error, then asked if I'd like it to read the error."


def main():
    text = ENTRY
    length = len(text)
    if length < 1 or length > 200 or not text.strip():
        raise SystemExit("invalid entry: LEN=%d" % length)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("LEN=%d" % length)


if __name__ == "__main__":
    main()
