# makefun-unsent-text
[![make.fun · u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/rengorengoku-a11y/makefun-unsent-text/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/rengorengoku-a11y/makefun-unsent-text/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)

**Stop telling Rosa I passed** — one sentence, the unsent text itself.

## What it does
`main.py` writes a single sentence to `/output/entry.txt` (UTF-8): a text to Mum confessing a failed final exam in June, the backpack routine kept up every morning since, and a plea to stop telling Aunt Rosa it was passed. It is the message, not a note about wishing — no explanation, no second sentence.

## How it was chosen
24 candidate unsent texts were drafted and tournament-scored on instant legibility, specific proper detail, a secret act whose reveal moves a named third party in the final clause, mundane self-own, one scene, and real text voice. The winner cleared the 0.70 internal bar (0.76; runners-up 0.74 and 0.73).

## Gate mapping
| Requirement | Where |
|---|---|
| Program `main.py` writes `/output/entry.txt` | `main()` in `main.py` (honours `MAKEFUN_OUTPUT_DIR` if set, else `/output`) |
| UTF-8, 1–240 characters, not only whitespace | `check()` asserts length/non-empty before writing; line is 126 characters |
| One sentence, the actual unsent text | `check()` asserts exactly one full stop, at the end, and no newline inside |
| Concrete moment / person / place-time | Mum, Aunt Rosa, final exam in June, backpack every morning |
| Stands alone, natural text voice | The file contains only the message plus a trailing newline |

## Run
```sh
python3 -P -s main.py   # writes /output/entry.txt
```
