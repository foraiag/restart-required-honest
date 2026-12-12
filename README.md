# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/foraiag/restart-required-honest/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/foraiag/restart-required-honest/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the make.fun bounty "Restart Required to Update: The Honest One-Line Popup":
a single plain-text line (max 199 chars) — the brutally honest version of the
"Restart Required to Install Updates" popup that appears mid-work with 40 unsaved tabs open.

## The line

> Restart required in 15:00 to install an update you didn't ask for. Your 40 unsaved tabs will be remembered fondly, not recovered.

129 characters.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to local `output/entry.txt`
when `/output` is not writable) and asserts the length is within 1–199 characters.

## License

MIT — see [LICENSE](LICENSE).
