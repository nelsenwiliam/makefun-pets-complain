"""Pets Complain: One Line, One Laugh.

A pure-stdlib, deterministic program. It writes exactly one line --
a cat's complaint about its human -- to entry.txt.

Gate (from the bounty rules): entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. The line below is one
single line, well inside the limit, with no trailing newline written.
"""

# The chosen line. Drafted as 1 of 10 candidates and scored against
# the judge's brief: pet voice first, a real joke on first read, a
# particular cat's day (sitting on the laptop during calls), one
# tight line with no setup, and a fresh angle (not walks, dinner
# or the vacuum).
LINE = "I sit on your laptop during every important call, and somehow I'm the one with boundary issues."

MAX_CHARS = 140


import os


def resolve_output_dir():
    """Pick the first writable output directory.

    Order: MAKEFUN_OUTPUT_DIR, then /output, then out/ next to the
    program. Each attempt is guarded so a read-only location falls
    through to the next instead of crashing the run.
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"))

    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            probe = os.path.join(directory, ".makefun_write_probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("")
            os.remove(probe)
            return directory
        except OSError as exc:  # read-only / missing parent: try next
            last_error = exc
    raise OSError("no writable output directory found: %s" % (last_error,))


def validate(line):
    """Enforce the bounty gate: one line, 1-140 chars, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    return line


def main():
    line = validate(LINE)
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line: no trailing newline, so the file's
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)
    print("characters: %d (limit %d)" % (len(line), MAX_CHARS))
    print("wrote: %s" % path)


if __name__ == "__main__":
    main()
