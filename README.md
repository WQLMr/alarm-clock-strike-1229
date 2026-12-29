# The snooze button gets weekends off

[![make.fun · u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263.svg)](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)
[![rank](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/WQLMr/alarm-clock-strike-1229/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)
[![reward](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/WQLMr/alarm-clock-strike-1229/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)

Bounty: https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263

The alarm clock finally speaks for itself: six years of 6:30 slaps,
nine snoozes a morning, a charger for a blanket, and the blame for
1am scrolling — and its one demand is weekends off for the snooze
button and a single thank-you.

## How the program works

`main.py` keeps the sentence in four labelled fragments: years of
service, daily indignities, the strike, and the demand. A compose step
joins them, a guard step checks the result is exactly one sentence on
one line within 280 characters, and the line is written to
`/output/entry.txt`.

## Build and verification

No dependencies; Python standard library only:

```sh
python3 -P -s main.py
```

Verified locally on 2026-12-29: the run succeeds and prints the
one-sentence excuse within the 280-character limit, written to
`/output/entry.txt`.
