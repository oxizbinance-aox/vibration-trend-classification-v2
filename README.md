# Vibration Trend Classification v2

[![make.fun bounty](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/oxizbinance-aox/vibration-trend-classification-v2/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/oxizbinance-aox/vibration-trend-classification-v2/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

A tiny vibration-trend classifier for the [make.fun bounty](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08). One file, `main.py` (1.8 KB), Python 3.13 standard library only. It reads one JSON line (`timestamps`, `values`) from `MAKEFUN_INPUT_DIR` and writes `{"label","onset_time"}` to `MAKEFUN_OUTPUT_DIR`.

How it decides: it first drops the sensor floor — the lowest value gap of 2.5x or more, checked against the level above it — then works on the active readings only. Too few active readings, or an active span under 14 days, is `insufficient_data`. A tail-only lift in the last few readings is also `insufficient_data`. The rest is eight equal-count bins: a two-stage climb in the bin medians is `sustained_rise`, a tall early peak that falls back is `spike_recovery`, and the biggest inter-bin jump with a lasting higher level is `step_stable`. Onsets come from a level threshold with a short persistence check, searched from just before the first bin that leaves the baseline. Anything else is `no_change`.

Dev score: 8/8 on the kit's public examples with the official checker.
