# Simulation results

Date: 2026-11-23. All results come from **simulation**. There is no real building data. Most parameters are assumptions [V]; sourced ones are marked [K] (`src/sim/*.py`). To reproduce:

```powershell
python scripts\run_leak.py
python scripts\run_tank.py
python scripts\run_checks.py   # extra robustness tests A–F (after run_leak.py)
```

---

## 1. Leak (V1): night leaks from booster pump data

**Setup.**
- Night window 00:00–05:00, 1 s polling, fixed-speed pump (SC, two-threshold control). The diaphragm pressure vessel is modelled with Boyle's law.
- Night use: flush and tap events, 0.5–3 events per hour [V].
- Leak models: pipe (orifice, Q ∝ √p) and toilet cistern (periodic refill pulses).
- The data given to the model resembles what would be read over Modbus:
  - Pressure: 0.1 bar steps, ±0.02 bar noise.
  - Pump "running" bit.
  - Calculated flow: used only for comparison.
- Vessel volume varies between runs: 24, 50 or 100 L [V].
- Each estimate is made from **7 nights** of data.

**Method** (`src/sim/leak_estimator.py`):
- While the pump is stopped the leak drains the vessel, so the stop time is T_off ≈ ΔV / Q.
- Night use only **shortens** a stop. The longest stops over 7 nights therefore form a narrow cluster around ΔV / Q.
- Three conditions must hold to report a leak:
  1. The cluster must be narrow (coefficient of variation ≤ 0.10).
  2. It must contain at least 4 stops.
  3. It must appear on at least 3 different nights.
- ΔV is calibrated once at installation by opening a **test valve with a known 10 L/h flow**. The reason is that the pump slightly overshoots its cut-out pressure, so Boyle's law underestimates the volume actually drawn.
- The threshold was chosen on 15 training seeds and results were measured on 20 separate test seeds. There are 260 test runs in total.

**Results (test set)**

| Indicator | Value |
|---|---|
| False alarms with no leak | 1 in 20 runs (5%) |
| Smallest leak with 90%+ detection | **20 L/h** (85–90% at 10 L/h) |
| Flow error on detected leaks (MAPE) | **10%** |
| Simple method: pumped volume / time | 131% mean error. It also counts night use as a leak; median bias +6.3 L/h. |
| Instantaneous calculated flow (Level 2 register) | Median **0 L/h** in every scenario. The pump is stopped for most of the night. |

Detection rate by leak rate:

| Leak (L/h) | 2 | 3 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|---|
| Pipe | 0.15 | 0.30 | 0.60 | 0.85 | 1.00 | 1.00 |
| Cistern | 0.20 | 0.30 | 0.65 | 0.90 | 1.00 | 1.00 |

- Detection gets harder as the vessel grows. The rate is 74% with a 24 L vessel, 62% with 50 L and 50% with 100 L (all leak rates combined). A large vessel has a large ΔV, so the stop time of a small leak exceeds the night window.
- **Cost context:** at the İSKİ (Istanbul) residential tier 1 tariff for November 2026 (water 44.63 + wastewater 22.28 = 66.91 TL/m³, excl. VAT; [Endeks24, 19.11.2026](https://www.endeks24.com/istanbul-da-suya-her-ay-zam-2027-de-de-surecek-tavan-yuzde-2)) 10 L/h ≈ 482 TL/month and 20 L/h ≈ 963 TL/month. The tariff is updated monthly, so these figures change too.

**Leak type: pipe or toilet cistern?**

The first attempt used a single feature (the pulsed fall in pressure). It worked only with the 24 L vessel; with 50–100 L vessels the cistern's refill pulse stays below the 0.1 bar step. A second physical signature was therefore added:

- **Pressure dependence:** The flow of a pipe leak depends on pressure (Q ∝ p^N1), so it drains the vessel faster in the high-pressure first half of the cycle. The flow of a cistern leak is independent of pressure.
  - Measure: (time spent below mid pressure) / (time spent above it).
  - The ratio is taken from the median of clean cycles. In a single cycle the difference is below the 0.1 bar step, but it becomes visible in the median of dozens of cycles over 7 nights.
  - The valve in the installation test behaves like a pipe, so the ratio is normalised by its value in that test.
- **Pulsed fall:** A cistern draws water in pulses, so pressure falls in steps. Measure: the 99th percentile of 30-second drops divided by their mean. This signature is visible with small vessels.
- **Classifier:** The two signatures, the leak rate, ΔV and their interactions go into a logistic regression. The interaction terms are needed because which signature helps depends on vessel size; without them test accuracy was 89%.

| Type classification (detected leaks) | Accuracy |
|---|---|
| Test set, overall (159 leaks) | **97%** |
| 24 L / 50 L / 100 L vessel | 100% / 94% / 92% |
| Robustness: pipe leak, N1 = 1.0 (0.5 in training) | 97% (30 runs) |
| Robustness: cistern refill volume 0.8 L (0.5 in training) | 100% (30 runs) |
| Robustness: cistern refill volume **0.3 L** | **63%** (30 runs) |

**Reading:**
- Leak types can largely be told apart in simulation.
- The separation weakens if the cistern refills in small pulses. We do not know how real cisterns refill [V].
- This claim will be tested in the final on the rig, with a real toilet cistern and a needle valve.

**Charts:** `leak_night_trace.png` (a night without a leak and a night with a 5 L/h leak), `leak_estimate_vs_true.png`.

---

## 2. Fresh Tank: tank level while the cut schedule changes

**Setup.**
- Building: 12 apartments, 36 people, 146 L per person per day [K, secondary source], or ≈5.3 m³ a day.
- Tank 10 m³ [V]. Refill from the mains 4 m³/h [V].
- 180 days in hourly steps. The first 14 days are excluded from the measurement.
- Water age is computed with a fully mixed model (EPANET "MIXED").
- Outage scenario [V], inspired by two real events: the changing frequency of cuts in İzmir, and Ankara supplying water only in low-use hours. There are three phases:
  - Days 0–60: every 3rd day, 23:00–05:00.
  - Days 60–120: every 2nd day, 09:00–21:00.
  - Days 120–180: every day, 08:00–22:00.
  - In addition, about 2 unannounced cuts a month, each 4–16 hours.
- Results are the mean of 20 random scenarios.

**Policies compared:**
- **Float valve:** Today's situation, tank always full.
- **Fixed rule:** The tank holds k days of average use.
- **Fixed schedule:** Fills in advance according to the first cut schedule, entered at installation (similar to Tanktronic). It is not updated when the schedule changes.
- **NABIZ:**
  - Learns the building's own outage pattern from the last 10 days. It checks every hour whether the mains has water with a short valve test [V].
  - Forecasts demand by hour of day at the 90th percentile.
  - Holds enough water to bridge the next expected cut, plus a "base reserve" for unannounced cuts.

| Policy | Mean water age (h) | Dry hours (166 days) |
|---|---|---|
| Float valve (always full) | 39.4 | 0.9 |
| Fixed schedule (set at installation) | 24.2 | **38.0** |
| Fixed rule, 1 day | 19.1 | 54.0 |
| Fixed rule, 1.25 days | 24.5 | 8.2 |
| Fixed rule, 1.5 days | 30.2 | 3.7 |
| **NABIZ, 12 h base** | 20.6 | 16.1 |
| **NABIZ, 18 h base** | 25.5 | 6.2 |
| **NABIZ, 24 h base** | 31.4 | 2.9 |

**An honest reading:**
- **Compared with the float valve:** NABIZ (18 h base) **lowers water age by 35%** (39 → 25 h). The price is about 6 dry hours in 166 days; with the float valve it is under 1 hour.
- **Compared with a fixed schedule set at installation:** **6 times fewer dry hours** (38 → 6) at the same freshness (≈25 h). When the schedule changes, the fixed schedule breaks down. This directly answers "why isn't a simple timer enough?".
- **Compared with a fixed rule:** The gain is **small**. The best-tuned fixed rule (1.25 days) comes very close to the NABIZ curve. The gap opens at the fresh end: at an age of about 20 hours, NABIZ gives 16 dry hours and the 1-day fixed rule 54. The right value of k, however, is only known in hindsight.
- Unannounced cuts cannot be predicted. Their risk is set by the "base reserve", a setting that leaves the choice between freshness and security to the manager.

**Charts:** `tank_tradeoff.png` (freshness vs. security curve), `tank_week_trace.png` (one week after cuts became daily).

---

## 3. Extra robustness tests (`scripts/run_checks.py`)

Outside the main test set, six conditions that stress the method were tried (A–F). A–E were run on 20 separate test buildings; vessel size and night use are random as in the main test. The leak type classifier is the model trained in the main test and was not retrained here (except in A, explained below).

**A. Control with a frequency converter (SCe).**
- According to the manual, SCe keeps the pressure constant and runs a "zero-flow test" at intervals: if there is no flow it stops the pump, and restarts it when pressure falls ([SC2.0-Booster manual, p.14](https://cms.media.wilo.com/dcidocpfinder/wilo629451/7984526/wilo629451.pdf)). The flow threshold and interval of the test are factory settings that we do not know. Assumed threshold 30 L/h, interval 60 s [V].
- **Leaks below the threshold:** The pump still stops and starts, and the method works. Detection is 85–90% at 5 L/h and 100% at 10 L/h and above; flow error is 8%.
- **Leaks above the threshold:** The zero-flow test never passes, so the pump runs all night. The method catches this as "did not stop all night" and flags a **large leak** (100% at 50 L/h). It cannot give the flow from Level 1 data.
- If the threshold changes, the boundary moves too: with a 15 L/h threshold a 20 L/h leak also becomes a "large leak"; with 60 L/h, the flow of a 50 L/h leak is measured.
- **Leak type:** The classifier trained on SC data did not work on SCe (52%, a coin toss). Pressure moves between 3.5 and 4.0 bar in SCe, and between 3.0 and 4.0 in SC. A classifier trained separately on SCe data with the same method (training seeds 1–15) reached **99%** on the test set. Each control mode therefore needs its own model. That model also failed at a flow outside its training range (50 L/h with a threshold of 60).
- False alarms: 2 of 20 buildings without a leak (10%). They reported small values, 0.8 and 4.1 L/h.

**B. The pressure vessel losing its air charge.**
- The pre-charge pressure of diaphragm vessels falls over time. The test-valve calibration made at installation (ΔV) goes stale and the flow estimate drifts.
- With losses of 0.3 / 0.6 / 1.0 bar after installation, flow error rose to 11% / 22% / 34%. Detection and type accuracy were not affected (98–100%).
- **Fix tried:** if ΔV is recomputed from the length of each pump run (ΔV ≈ pump flow × run time, scaled by the ratio at installation; pump flow 2 m³/h [V]), the error falls to **3%**. This will be added to the model in the final.
- Note: vessel air loss is a maintenance need in itself. The same calculation would show ΔV shrinking over time, so a separate "vessel is losing air" warning is possible. This was not tested in simulation.

**C. Noisier pressure sensor (±0.05 bar, ±0.02 in the main test).** Detection 94%, flow error 2%, type 96%, false alarms 5%. The effect is small.

**D. Busier nights (3–5 uses per hour, 0.5–3 in the main test).** Detection fell to **73%** and false alarms were **10%** (2 of 20 buildings). The more use there is, the fewer clean stops remain. Buildings with night-shift workers or many residents may need longer observation (14 nights instead of 7); this was not tried.

**E. Sparse data arriving from the cloud (10 s / 60 s / 5 min).**
- Why it matters: Wilo's remote monitoring platform is Wilo-Monitor. Data may reach it less often than once a second; we do not know the interval. It decides whether the algorithm can run directly in Wilo-Monitor or needs a device in the basement.
- **If the "pump running" bit is read sparsely, the method breaks down.** Each pump run lasts only ≈9 seconds, so sparse sampling misses most of them. Detection falls to 54% at 10 s and 6% at 60 s.
- **With the start counter it works.** The cumulative start counter of the Wilo control unit (register 40077/40081) misses no start. Results for the variant that takes start times from the readings where the counter increased (`start_intervals`):

| Polling interval | Detection | Flow error | False alarms |
|---|---|---|---|
| 10 s | 88% | 5% | 5% |
| 60 s | 88% | 5% | 5% |
| 5 min | 85% | 12% | 10% |

- By leak rate (60 s): 62% at 5 L/h, 88% at 10 L/h, 100% at 20 and 50 L/h. This is on a par with the per-second data in the main test.
- **This variant does not give the leak type.** Type separation uses the shape of the pressure within a cycle and needs per-second pressure.
- **Conclusion (architecture):** Flow, cost and the tank suggestion can be computed directly in Wilo-Monitor from 1-minute start counter data; no separate device is needed in the basement. Leak type needs per-second data, computed inside or next to the control unit. That can be a second phase.

**F. The load a leak puts on the pump (extra starts).** As a leak drains the vessel, the pump starts on its own; number of starts ≈ leak rate / ΔV. In simulation (no night use, per hour):

| Vessel | ΔV | 5 L/h | 10 L/h | 20 L/h |
|---|---|---|---|---|
| 24 L | 4.6 L | 1.0 | 2.0 | 4.0 |
| 50 L | 9.5 L | 0.4 | 1.0 | 2.0 |
| 100 L | 19.0 L | 0.2 | 0.4 | 1.0 |

- A leak runs day and night, so a 10 L/h leak with a 24 L vessel means ≈48 extra starts a day. Without a leak, night use (1.5 events per hour) produces only ≈0.9 starts/h.
- We did not quantify the effect of starts on pump life. That needs the permitted number of starts for the pump and motor from Wilo. The energy effect is small: the lost water is being pumped anyway, and the extra energy is proportional to the leak volume.

**A known risk that was not simulated: a leaking pump check valve.** While the pump is stopped, water flows back into the tank through the check valve. This also drains the vessel at a pressure-dependent rate, so to NABIZ it looks like a "pipe leak". No water is lost (it returns to the tank), but the pump runs for nothing and the valve needs maintenance. Level 1 data cannot tell it apart from a leak inside the building. The report should name it as the first place for the plumber to check.

---

## 4. Extra experiments: large vessel and out-of-model test

Details: [`strengthen.md`](strengthen.md) (`scripts/run_strengthen.py`).
- The detection limit grows with vessel size: 5 L/h at 24 L, 10 L/h at 50 L, 20 L/h at 100 L. Using 14–21 nights instead of 7 does not improve detection, and with a large vessel it raises false alarms.
- In a building and usage the estimator was not designed for (old cistern, 2.5–3.5 bar, 2× noise): detection of ≥10 L/h leaks 97%, flow error 10%, false alarms 0%.

## Limits
- The real threshold and behaviour of the SCe zero-flow test are unknown; the values in the model are assumptions.
- The pressure vessel volume, its pre-charge pressure and Wilo's real control behaviour are assumptions.
- The mixing model of the tank is an assumption. In a LIFO-type tank the age would be higher.
- There are no real or rig measurements. The next step is `docs/v1-test-rig.md`.
