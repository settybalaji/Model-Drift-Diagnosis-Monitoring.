# Handover note: loom-health model v1

From: the external contractor who built v1 (fictional). To: Tantuvi Textiles maintenance team. 4 September 2026.

## What it does

- Every reading from a loom's vibration logger comes with ten summary features (see below).
- v1 gives each reading one of four conditions: `normal`, `bearing_wear`, `belt_slip`, `misalignment`.
- It also gives a confidence between 0 and 1.
- The maintenance screen shows any reading that is not `normal`.

## Features

| Feature | Meaning |
| --- | --- |
| `rms_g` | Overall vibration level, in g |
| `peak_g` | Largest swing in the reading, in g |
| `crest_factor` | `peak_g` divided by `rms_g` |
| `kurtosis` | How spiky the signal is |
| `running_speed_hz` | Strongest low-frequency peak. About 10 Hz on an RL-6 loom at 600 picks per minute |
| `speed_jitter_pct` | How much the beat-to-beat time varies, in percent |
| `spectral_centroid_hz` | The "centre of mass" of the spectrum |
| `band_low_g2`, `band_mid_g2`, `band_high_g2` | Vibration energy in the low, middle and high frequency bands, in g squared |

The gateway computes these on the logger's data and sends them every reading.
It sends two readings per loom per day: one around 02:30 and one around 14:30, plant time.

## Training

- Data: `data/reference_window.csv`. 1 June to 30 August 2026. One labelled reading per loom per day.
- 40 looms, all RL-6, all on logger firmware 2.2. Labels from technician checks during the pilot.
- Model: multinomial logistic regression. Some features are log-transformed, then all are standardised.
- The full model is in `model/model_v1.json`. `model/score_v1.py` scores a CSV with it.
- v1 does not use `loom_id`, `hall` or `firmware` as inputs.

## Results

- **Accuracy: 98%** on the reference window.
- The model is stable. We do not expect it to need retraining.

## Monitoring

- I started `monitor.py` for weekly drift checks (Population Stability Index). It is not finished.
