import os

# Decode one run-length encoded line: pairs of a lowercase letter and its
# decimal count (e.g. a3b2c1 -> aaabbc), followed by a single newline.
#
# Benchmarked against a translate/split version (letters and counts split
# apart with bytes.translate, then zipped) and a map(mul, ...) version on
# the public practice/large inputs plus synthetic mostly-ones and two-digit
# lines: this byte loop was fastest on every large input. It avoids the re
# module entirely (importing it costs more than decoding), keeps the output
# in a bytearray extended in place (no list of 100k pieces to join), and
# uses one lookup table indexed by byte value: slots 48-57 hold digit
# values, slots 97-122 hold the one-byte strings for the letters, so both
# the count accumulation and the run flush are a single list index.


def main():
    get = os.environ.get
    in_dir = get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    fd = os.open(in_dir + "/" + name, os.O_RDONLY)
    data = os.read(fd, 1048576)

    table = [i - 48 for i in range(97)] + [bytes([i]) for i in range(97, 123)]
    out = bytearray()
    letter = data[0]
    count = 0
    for b in data[1:]:
        if b >= 97:  # a letter: flush the previous run, start a new one
            out += table[letter] * count
            letter = b
            count = 0
        elif b >= 48:  # a digit of the current count (the final LF is skipped)
            count = count * 10 + table[b]
    out += table[letter] * count
    out += b"\n"

    fd = os.open(out_dir + "/" + name[:-2] + "out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o666)
    written = os.write(fd, out)
    while written < len(out):
        written += os.write(fd, out[written:])


main()
