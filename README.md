[![make.fun](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![Rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/daiyang11/makefun-placard-3026/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![Reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/daiyang11/makefun-placard-3026/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

Entry for the [make.fun bounty "Placard from 3026"](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae) ($2, winner-take-all).

## The entry

> Charging cable, 2026. Ritual tether binding the communication slab to wall current. Owners carried spares, lost them daily, and blamed the household's invisible cable thief — a spirit archaeologists have yet to identify.

A deadpan museum label: the humble charging cable as a ritual tether, its owners forever losing spares and blaming an invisible household cable thief — a spirit the archaeologists of 3026 have yet to identify.

## What it does

`main.py` writes that one line to `/output/entry.txt`, exactly as the bounty requires. It also writes the same line to `./output/entry.txt` next to the script, so the result can be verified locally. The output is fully deterministic: a fixed, hand-written line, no randomness, no network, no input files.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the program (entrypoint)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
