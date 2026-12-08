[![make.fun · u-anhtan7d123-the-office-one-liner-open-0f603e8f](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/hajilok/u-anhtan7d123-the-office-one-liner-open-0f603e8f/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/hajilok/u-anhtan7d123-the-office-one-liner-open-0f603e8f/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?ref=41fw6r6c)

# The Office One-Liner Open

Deterministic `program/v1` entry for [The Office One-Liner Open](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f?ref=41fw6r6c) on [make.fun](https://make.fun/r/41fw6r6c).

## Overview

`main.py` writes a single, deterministic, cliché-free office one-liner (134 pure ASCII bytes, well within the 1–280 UTF-8 character gate) to `/output/entry.txt`.

The shipped line was selected via a two-generation, blind two-order (`A vs B` and `B vs A`) pairwise tournament against the sealed five-criterion office-comedy rubric:

1. Rooted squarely in classic office life (combining a colleague, a coffee run, and a budget meeting).
2. Lands on an earned, un-telegraphed forensic twist with zero self-explanation.
3. Zero corporate stock phrasing or clichés.
4. Tight word economy (`134` UTF-8 bytes) with zero throat clearing and zero trailing whitespace.
5. Natural, overheard break-room voice.

## Run Locally

```bash
python3 main.py --output /tmp/entry.txt
cat /tmp/entry.txt
```

In the `make.fun` sandbox (no arguments), `python3 main.py` writes directly to `/output/entry.txt`.

## License

[MIT](LICENSE)
