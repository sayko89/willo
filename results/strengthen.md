# Extra experiments: large vessel and out-of-model test

Date: 2026-11-23 · Script: `scripts/run_strengthen.py` · Raw results: `results/strengthen_runs.csv`, `results/strengthen_summary.json` · 810 runs

All results come from **simulation**. The samples are small (12–15 runs per cell), so read the rates with an uncertainty of ±10–15%.

## A. Large vessel: does the method work in a large complex?

The first target segment is large complexes with Wilo SiBoost. These buildings have a large pressure vessel and more night use. We measured the detection rate by vessel size and number of nights used. Pipe leak, night use 0.5–3 events per hour.

**Detection rate, 7 nights (by leak rate):**

| Vessel | 5 L/h | 10 L/h | 20 L/h | 50 L/h | False alarms (no leak) | Flow error |
|---|---|---|---|---|---|---|
| 24 L | 92% | 100% | 100% | 100% | 8% | 2% |
| 50 L | 50% | 100% | 100% | 100% | 17% | 5% |
| 100 L | 25% | 75% | 100% | 100% | 17% | 11% |

**Reading:**
- **The detection limit grows with vessel size.** The physics is simple: stop time T_off = ΔV / Q. With a large vessel, the stop caused by a small leak becomes too long to fit into the quiet part of the night. Detection is reliable from 5 L/h with a 24 L vessel, 10 L/h with 50 L and 20 L/h with 100 L.
- **Using more nights is not the answer.** The detection rate did not change with 14 and 21 nights, while false alarms rose with the large vessel (100 L, 21 nights: 67%). We therefore stay with 7 nights.
- **What it means for the product:** ΔV is measured at installation (test-valve calibration), so the building's detection limit is known from the start. The report carries this line: "Smallest leak we can see in this building: X L/h". A 20 L/h limit may not sound small for a large complex, but it equals one continuously running cistern in a single apartment: ≈14 m³ and ≈960 TL a month.
- **The segment statement in the slides** was corrected accordingly: "complexes with SiBoost, limit ≈20 L/h with a large vessel; buildings with simple pumps, limit 5–10 L/h".

## B. Out-of-model test: does the result depend on the simulator's own assumptions?

The estimator was developed with the simulator's default building and night use. In this test the building and usage were deliberately **different**, and the estimator code was unchanged:
- old-style cistern (8–12 L, faster refill)
- longer tap use (10–60 s)
- busier nights (1–3 events per hour)
- different pump setpoints (2.5–3.5 bar)
- twice the pressure sensor noise

| | Main experiment (same model) | Out-of-model test |
|---|---|---|
| Detection, ≥10 L/h | 85–100% | **97%** |
| Detection, 5 L/h | — | 52% |
| Flow error (detected leaks) | 10% | **10%** |
| False alarms | 5% | **0%** |

Type separation was not measured in this test, because the type model was trained on default building data. A new building type needs retraining or calibration at installation. That is a subject for the rig test in the final.

**Limit:** This test is also a simulation. It shows that the method "also works under different assumptions", not that it "works in a real building". The answer to that question is the 12 V rig test and a real SiBoost record (`docs/v1-test-rig.md`, `docs/canvas-draft.md` §8).
