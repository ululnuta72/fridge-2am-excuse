# The 2 AM Fridge Excuse

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/ululnuta72/fridge-2am-excuse.svg)](https://make.fun/c/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/ululnuta72/fridge-2am-excuse/rank.svg)
![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/ululnuta72/fridge-2am-excuse/reward.svg)

One line, at most 15 words and 100 characters: the excuse a smart fridge
gives at 2 AM when every snack is gone. It apologises, tries to pin the
blame on the freezer, then gives up and points at the real culprit — the
person who kept coming back all night.

## Run it locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
cat /tmp/fridge-out/entry.txt
```

`main.py` checks the line against the rules (single line, trimmed, plain
ASCII, word and character limits) before writing it to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR`, falling back to `/output` when that variable is
unset.
