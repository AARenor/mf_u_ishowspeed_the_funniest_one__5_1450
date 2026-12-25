# Alarm clock excuse

This repository contains a small Python 3.13 program that writes one short
text entry. It uses only the Python standard library and does not use the
network.

Run it with an explicit output directory:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the directory when needed and writes `out/entry.txt`.
When `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` can select the directory;
with neither variable set, the destination is `/output/entry.txt`. The
character count is printed to standard error.

The file contains UTF-8 bytes for the entry text. No trailing newline is
added, so the file ends immediately after the final character.

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/AARenor/mf_u_ishowspeed_the_funniest_one__5_1450/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/leaderboard)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/AARenor/mf_u_ishowspeed_the_funniest_one__5_1450/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
