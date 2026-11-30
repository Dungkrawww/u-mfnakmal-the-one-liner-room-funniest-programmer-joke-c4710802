import os

# The One-Liner Room: Funniest Programmer Joke (make.fun, $2, Growth).
# Judge brief (RULES.txt, verbatim scoring criteria, most important first):
# 1. Is a joke about programming told in one line, the kind a programmer
#    recognises from their own week.
# 2. Turns on the last few words: the setup does not announce where the
#    laugh is coming from.
# 3. Is clear on first read, with no footnote, in-joke explanation or
#    second pass needed.
# 4. Sounds like something a person would actually say out loud rather
#    than a definition with a pun bolted on.
# 5. Keeps every word working, so nothing can be cut without losing
#    the joke.
#
# The line: first-person spoken voice (criterion 4), a programmer-recognisable
# week (renaming a bug instead of fixing it, criterion 1); the turn lands on
# the last few words (criterion 2) — the promotion was for the documentation,
# not the fix; no oldest excuse in the book (no "worked on my machine", no
# "someone pushed to prod", no "it's not a bug, it's a feature"); every word
# carries the joke (criterion 5).
LINE = 'I renamed the bug "legacy behavior" and got a promotion for the documentation.'

def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space.
    assert LINE.strip(), "line must not be only white space"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 characters, got {len(LINE)}"
    LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
