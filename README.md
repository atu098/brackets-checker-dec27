# brackets-checker-dec27
[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=brackets-checker-dec27)
[![Rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/atu098/brackets-checker-dec27/rank.svg)](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=brackets-checker-dec27)
[![Reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/atu098/brackets-checker-dec27/reward.svg)](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=brackets-checker-dec27)

For each line of the input file, say whether its brackets
`()[]{}` are balanced and properly nested, writing `true` or
`false` per line. Only those six characters count; every other
character is ignored, and lines end at LF and nowhere else.

`main.py` (pure Python standard library) reads the single `.in`
file from `MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the
matching `.out` file to `MAKEFUN_OUTPUT_DIR` (fallback `/output`).
It works on raw bytes, strips non-bracket bytes with
`bytes.translate`, and checks nesting with an explicit stack, so
deep nests and million-byte lines stay fast.
