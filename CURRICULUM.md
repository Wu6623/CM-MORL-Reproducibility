# Curriculum-on-objectives

Binding supervision comes from experimental deep-mutational-scanning measurements. Developability uses sequence-level biophysical proxies. The curriculum begins with binding alone, then introduces the proxy objective gradually.

## Equation (7)

The default run uses 80 one-based training rounds. Both ends of each range are included.

| Stage | Rounds | Developability weight $w_t$ |
| --- | --- | --- |
| 1 · Binding | 1–15 | $0$ |
| 2 · Linear ramp | 16–40 | $0.6(t-16)/24$ |
| 3 · Fixed weight | 41–80 | $0.6$ |

The factor 0.6 in the middle expression sets the height of the ramp. The weight is zero at round 16, equals 0.3 at round 28, and reaches 0.6 at round 40. Round 41 carries that value forward. [Configuration](TRAINING_CONFIG.yaml)

## Sensitivity analysis

| Setting | Success (%) | DevPass (%) | OptGap |
|---|---:|---:|---:|
| w_max = 0.4 | 88.7 ± 12.2 | 89.7 | 0.099 |
| w_max = 0.6 | 95.2 ± 5.5 | 96.6 | 0.110 |
| w_max = 0.8 | 96.3 ± 4.7 | 97.6 | 0.111 |
| Stage 2 = 30 | 96.2 ± 3.9 | 97.0 | 0.104 |
| Stage 2 = 50 | 94.2 ± 8.5 | 95.3 | 0.112 |

At the three tested maximum weights, mean joint success ranged from 88.7% to 96.3%. The 0.8 setting produced the highest reported success. The default 0.6 setting had an optimization gap of 0.110, compared with 0.111 at 0.8.

“Stage 2 = 30” and “Stage 2 = 50” are the labels in the supplied sensitivity results. The round-by-round schedule above applies to the default configuration.
