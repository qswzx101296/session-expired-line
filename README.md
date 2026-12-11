# Session Expired Line

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/qswzx101296/session-expired-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/qswzx101296/session-expired-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A one-line rewrite of the dreaded expired-session notice. It keeps the
recognizable "session has expired / log in again" wording, then turns the
real sting — losing an hour of unsaved work and having to retype it from
memory — into the setup, so the final twist lands on the security excuse
turned against the user: the work was deleted "to keep it safe from you."

## Run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt`. For local testing, set
`MAKEFUN_OUTPUT_DIR` to another directory:

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```
