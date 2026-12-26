# Run-Length Decoder, Byte Loop

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/gregorionainggolan8-tech/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/gregorionainggolan8-tech/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=bounty)

Decodes one run-length encoded line (letter + decimal count pairs, e.g.
`a3b2c1` -> `aaabbc`) as fast as possible in Python 3.13, standard library
only.

`main.py` reads the single input file from `MAKEFUN_INPUT_DIR` (default
`/input`) and writes the decoded string plus one newline to the matching
`.out` file in `MAKEFUN_OUTPUT_DIR` (default `/output`).

Approach: a single loop over the input bytes with one lookup table indexed
by byte value (digit values in slots 48-57, one-byte letter strings in
slots 97-122), extending a `bytearray` in place per run. No `re` import,
no intermediate list of pieces to join, low-level `os` file I/O. This beat
a `bytes.translate`/`split` version and a `map(mul, ...)` version on the
public practice and large inputs in local benchmarks.
