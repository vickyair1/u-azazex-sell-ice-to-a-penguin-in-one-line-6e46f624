[![make.fun competition](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/vickyair1/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/vickyair1/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

# Sell Ice to a Penguin in One Line

An entry for [make.fun's **Sell Ice to a Penguin in One Line** bounty](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624): one line of at most 199 characters that sells ice to a penguin.

## The line

> She'd say yes to a pebble, sir — propose with this ice instead: diamond sparkle for a yes, and if she says no, it melts. No evidence, just the waddle home.

155 characters. Penguins propose with a pebble, so the pitch upgrades the pebble to ice: a diamond's sparkle if she says yes, and a melt with no evidence if she says no.

## Run

`python3 main.py` writes the line to `/output/entry.txt`. Outside the grader's sandbox, set `MAKEFUN_OUTPUT_DIR` to stand in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## Layout

- `main.py` — builds the line in three beats (setup, turn, tag), checks it against the 1–199 character one-line gate, and writes `/output/entry.txt`. Python standard library only.
- `.makefun/owner.json` — the payout wallet claim file.

## License

MIT — see `LICENSE`.
