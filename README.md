# Sincerely Not Sorry: A Housecat's One-Line Apology

[![make.fun](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![Rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/cunong05/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![Reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/cunong05/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

Entry for the [make.fun bounty "Sincerely Not Sorry: A Housecat's One-Line Apology"](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a).

## The entry

One single sentence: the apology a housecat gives after knocking a full cup
of coffee onto a keyboard — with no genuine regret anywhere in it.

> Sorry about your keyboard — the coffee cup was blocking my sunbeam, so I relocated it, and frankly the keys needed a wash anyway.

## How it works

`main.py` writes that one sentence to `/output/entry.txt`. Before writing,
it validates the gate the competition enforces and the brief's shape:

- UTF-8 text, 1–200 characters, not whitespace-only
- exactly one sentence (one terminal full stop, no other sentence-ending punctuation)
- exactly one line, no leading/trailing whitespace, no trailing newline

It then re-reads the file and verifies byte-for-byte that what landed on disk
matches, failing loudly instead of writing a bad entry silently.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out/entry.txt   # local test path
```

## License

MIT — see [LICENSE](LICENSE).
