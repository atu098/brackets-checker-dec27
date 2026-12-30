# Draft notes (brackets-checker-dec27)
# 1. Only six ASCII bytes matter: ( ) [ ] { }; all else is noise.
# 2. Quotes, backslashes, comments and tags mean nothing here, so a
#    bracket inside "..." or after a backslash still counts.
# 3. Angle brackets and full-width look-alikes are other characters;
#    raw bytes make that automatic, as UTF-8 lead/continuation bytes
#    are >= 128 and never equal a bracket code (BOM/NUL likewise).
# 4. Lines end at LF only: VT, FF, U+0085, U+2028, U+2029 stay in
#    their line, so I split on b"\n" and never use splitlines.
# 5. A trailing LF ends the last line without starting a new one,
#    but two trailing LFs mean an empty last line; dropping one
#    final split piece gets both right. Empty/blank lines: true.
# 6. Nesting uses an explicit stack of expected closers, never
#    recursion, because nests can be 10,800 deep.
# 7. Crossed kinds like ([)], a closer on an empty stack, or
#    openers left at line end are false; state never crosses lines.
# 8. Output is exactly b"true\n"/b"false\n" per line, one write.
# 9. Dirs: MAKEFUN_INPUT_DIR/MAKEFUN_OUTPUT_DIR, else /input,
#    /output; the single .in stem names the .out file.
import os

OPEN_TO_CLOSE = {40: 41, 91: 93, 123: 125}  # ( -> )  [ -> ]  { -> }
# Every byte except the six brackets, for bytes.translate deletion:
# stripping a 1,000,000-byte prose line in C beats scanning it in
# Python, and afterwards only bracket bytes remain to check.
DELETE_NON_BRACKETS = bytes(
    b for b in range(256) if b not in (40, 41, 91, 93, 123, 125))


def line_is_balanced(line):
    stack = []
    push = stack.append
    pop = stack.pop
    get = OPEN_TO_CLOSE.get
    for byte in line.translate(None, DELETE_NON_BRACKETS):
        closer = get(byte)
        if closer is not None:
            push(closer)
        elif not stack or pop() != byte:
            return False
    return not stack


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    if data:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()
    else:
        lines = []
    out = [b"true\n" if line_is_balanced(line) else b"false\n"
           for line in lines]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
        handle.write(b"".join(out))


if __name__ == "__main__":
    main()
