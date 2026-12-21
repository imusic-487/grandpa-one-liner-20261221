import os

# Conception: the joke is grandpa treating the family thermostat like a
# kingdom. The deadpan beats ("Three days, no guesses.") sell his pride
# better than explaining the freezing house at length, so the line was
# tightened to short, flat statements ending on the power punchline.
GRANDPA_TEXT = (
    "I set the thermostat password to 'ask your grandfather.' "
    "Three days, no guesses. The house is freezing. "
    "I have never felt more powerful. - Grandpa"
)


def _write_entry(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(GRANDPA_TEXT + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        _write_entry(os.path.join(out_dir, "entry.txt"))
    except OSError:
        _write_entry("entry.txt")


if __name__ == "__main__":
    main()
