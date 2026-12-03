# Vibration Trend Classification v2

[![make.fun bounty](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/oxizbinance-aox/vibration-trend-classification-v2/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/oxizbinance-aox/vibration-trend-classification-v2/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

A tiny vibration-trend classifier for the [make.fun bounty](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08). One file, `main.py` (1.8 KB), Python 3.13 standard library only: it drops the sensor floor, bins the active readings, and calls `sustained_rise`, `spike_recovery`, `step_stable`, `insufficient_data` or `no_change` with an onset from a level threshold. It reads one JSON line from `MAKEFUN_INPUT_DIR` and writes `{"label","onset_time"}` to `MAKEFUN_OUTPUT_DIR`.

Dev score: 8/8 on the kit's public examples with the official checker.
