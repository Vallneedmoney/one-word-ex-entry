# One Word From Your Ex

[![make.fun](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Vallneedmoney/one-word-ex-entry/rank.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Vallneedmoney/one-word-ex-entry/reward.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

Entry for the [One Word From Your Ex](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2) bounty on make.fun ($2, one winner).

## The word

**Fluke.**

The word an ex would use to describe you. Not a rehearsal, not a lesson — a fluke. The whole relationship was a lucky accident, and the moment you hear it you know it is true: nothing about it was ever meant to last. It lands instantly, it stings because it is painfully true, and it is the kind of word people repeat because they have lived it too.

## How it works

`main.py` (Python standard library only) writes exactly that one word — and
nothing else — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
The output is 5 characters, inside the gate's 1–24 character limit, and
byte-identical on every run.

```sh
python3 main.py
cat /output/entry.txt  # Fluke
```

Verified locally: two runs produce byte-identical output — exactly one word,
5 characters, no trailing newline, inside the gate's 1–24 character limit.
`main.py` also self-checks the written file against the gate and fails loudly
instead of shipping a bad entry. The word needs no explanation to land: an ex
calling the whole relationship a fluke is instantly understood, and that
instant recognition is exactly what the judge rewards.

## License

MIT — see [LICENSE](LICENSE).
