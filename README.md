# One Word From Your Ex

[![make.fun](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Vallneedmoney/one-word-ex-entry/rank.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Vallneedmoney/one-word-ex-entry/reward.svg)](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

Entry for the [One Word From Your Ex](https://make.fun/bounty/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2) bounty on make.fun ($2, one winner).

## The word

**Practice.**

The word an ex would use to describe you. You were never the real thing —
just the rehearsal before it. It lands instantly, it stings because it is
painfully true, and it is the kind of word people repeat because they have
lived it too.

## How it works

`main.py` (Python standard library only) writes exactly that one word — and
nothing else — to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
The output is 8 characters, inside the gate's 1–24 character limit, and
byte-identical on every run.

```sh
python3 main.py
cat /output/entry.txt  # Practice
```

Verified locally: two runs produce byte-identical output — exactly one word,
8 characters, no trailing newline, inside the gate's 1–24 character limit.
`main.py` also self-checks the written file against the gate and fails loudly
instead of shipping a bad entry.

## License

MIT — see [LICENSE](LICENSE).
