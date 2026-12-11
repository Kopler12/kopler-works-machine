# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Kopler12/kopler-works-machine/rank.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Kopler12/kopler-works-machine/reward.svg)](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

One line, at most 200 characters: the excuse that comes right after
"it works on my machine" when it very clearly does not work anywhere else.

This entry is a specific confession rather than a generic bug joke: a single
3:47am test run as admin, on yesterday's cache, with `DEBUG=true` — followed
by the CEO clicking Pay twice at the 9am demo, in UTC-5. Every detail that
differed between the laptop and the real world is in the line: the hour, the
privileges, the stale cache, the undocumented env var, the timezone, the
person watching, and the double click.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (creating `/output` if needed).

## License

MIT — see [LICENSE](LICENSE).
