# V1 Simulation Design: Booster Pump = Leak Sensor

Status: design phase, no code. Date: 2026-11-17.

**Marks:**
- **[K]**: sourced.
- **[V]**: assumption (no source; must be verified with real data or the rig).
- **[T]**: derived (computed from sourced values).

Signals and registers are identical to those verified in `docs/v1-validation.md`.

---

## 0. Main argument: why the leak is derived from the cycle pattern and not from the pump's flow

1. **With a small leak the pump is off most of the time.**
   - At low flow, SCe periodically runs a zero-flow test. If there is no flow it stops the pump [K: SC2.0-Booster manual p.14].
   - Once the pump stops, the building is fed from the pressure vessel. The pump does not run until pressure falls to the cut-in threshold.
   - At night, with no use and only a small leak, the pump is **off** for most of the time.
2. **While the pump is off, calculated flow cannot see the leak.**
   - With the pump stopped, the `flow` value depends on the model and software version [K: CIF data point list, flow description].
   - While the pump runs, what is measured is the pump flow filling the vessel, not the leak flow.
3. **The resolution of calculated flow is not enough either.**
   - The `flow` register comes in 0.1 m³/h steps, i.e. **100 L/h** [K: CIF list].
   - The leaks we target are in the 2–50 L/h range [V]. All of them are below a single resolution step.
   - Wilo also says this value should not be used for closed-loop control [K].
4. **A leak draws water from the vessel while the pump is off. This shortens the stop time (T_off).**
   - In a cycle without use: **Q_leak ≈ ΔV_vessel / T_off**.
   - ΔV_vessel is the volume of water drawn from the vessel between cut-out and cut-in pressure (from Boyle's law, §2.1).
   - T_off is measured with **1 s resolution** by reading the pump "running" bit every second.
   - Example: with ΔV = 5 L [V] and a 5 L/h leak, T_off ≈ 3600 s. A resolution of 1 s is more than enough for this measurement [T].
5. **With a large leak the situation is reversed.**
   - If the leak is larger than the threshold of the zero-flow test, the test fails and the pump runs **continuously** all night.
   - In that case the leak shows as "continuous running at night" in Level 1, and in the `powerInput` and `flow` signals in Level 2.
   - The threshold of the zero-flow test is set at the factory and only Wilo service can change it [K: manual p.14]. We do not know its value, so it is kept as a **parameter** [V].

The simulation will show this argument with the **S-ARG** scenario (§4).

---

## 1. Scope: MVP and Advanced

| | **MVP** (coded in 1 day, interim submission 22 November) | **Advanced** (final on 5 December) |
|---|---|---|
| Control | Simplified SC: two-threshold on-off. SCe: stopping with a zero-flow test. Single pump. | 2–4 pumps, lead pump rotation, p-v mode |
| Pump | Constant nominal flow while running (SC), or flow matching the output (SCe) | **H(Q) curve and affinity laws**, efficiency curve η(Q) |
| Vessel | Isothermal Boyle's law | Polytropic expansion, loss of pre-charge pressure (vessel fault) |
| Leak | Pipe: orifice, N1 = 0.5. Cistern: periodic refill pulses. | FAVAD, N1 0.5–1.5. Continuously running cistern. Check valve leak. |
| Demand | Poisson events, daily profile | User profiles such as elderly residents or night shifts, seasonality |
| Modbus | 0.1 bar quantisation, 1 s polling, cumulative counters | Missed and delayed readings, sensor drift, register overflow |
| Model | Physics-based estimator + simple type classifier | ML model trained in simulation, validation on the rig, changepoint detection over weeks |
| Level 2 | Simple power model (constant H and η) | Power and speed from the pump curve |

---

## 2. Physical model (MVP)

### 2.1 Pressure vessel (diaphragm)
- The system is assumed to have a diaphragm pressure vessel [V]. I did not verify whether the vessel is standard or an accessory on SiBoost2.0 Smart Helix VE.
- **Boyle's law** (isothermal [V]): p_abs · V_gas = p0_abs · V0
  - V0: vessel volume.
  - p0: pre-charge pressure.
  - p_abs = p_gauge + 1.013 bar.
- Volume of water in the vessel: **V_w(p) = V0 · (1 − p0_abs / p_abs)**
- Water that can be drawn between cut-in (p_on) and cut-out (p_off) pressure:
  **ΔV = V0 · p0_abs · (1/p_on_abs − 1/p_off_abs)** [T]
- Mass balance: **dV_w/dt = Q_pump − Q_demand − Q_leak**
- Pressure: **p_abs = p0_abs · V0 / (V0 − V_w)**

### 2.2 Control

**SC (fixed speed, two-point control)** [K: manual p.10]
- The pump runs when pressure falls below p_on.
- It stops when pressure rises above p_off and the delay has elapsed.

**SCe (constant pressure and zero-flow test)** [K: manual p.11–14]
- The pump keeps the pressure at the setpoint.
- While a single pump runs at low speed, a zero-flow test is made every T_zf seconds.
- Equivalent in the MVP: if Q_out < Q_zf the test passes, and the pump stops after t_follow [V: Q_zf, T_zf, t_follow].
- After stopping, the pump restarts when pressure falls to the activation threshold (p_set − Δp_on).

### 2.3 Pump (MVP)
- **SC:** While running, Q_pump = Q_nom [V].
- **SCe:** While running, p = p_set is maintained, i.e. Q_pump = Q_demand + Q_leak. The only exception is that it runs at Q_nom for a short time while the vessel refills [V].
- **Speed:**
  - SC: n = n_nom.
  - SCe: n = n_min + (n_max − n_min) · Q_pump / Q_max (linear) [V]. A realistic model will use the affinity laws in Advanced.

### 2.4 Power (Level 2, MVP)
- **P_el = ρ · g · Q_pump · H / η_tot + P_0**
  - H ≈ p / (ρ·g): suction pressure is neglected [V].
  - η_tot constant [V].
  - P_0: consumption of the electronics [V].
- When the pump is stopped, P_el = P_standby [V].
- Physical relation [K]: P_hydraulic = ρ·g·Q·H.

### 2.5 Leak models
- **Pipe leak (orifice):** **Q = C_d · A · √(2·p/ρ)**, i.e. Q ∝ p^0.5.
  - FAVAD generalisation: Q ∝ p^N1.
  - N1 = 0.5 for rigid leaks, 1.5 for flexible ones [K: [Autodesk InfoWorks WS Pro, Leakage Modeling](https://help.autodesk.com/cloudhelp/ENU/INFWP-UserGuide/files/GUID-C33F20D8-17A4-4D10-9883-FF8D91DF9D04.htm)].
  - N1 = 0.5 in the MVP. In Advanced it will be drawn at random from 0.5–1.5.
  - C_d·A is calibrated to give the target leak rate (L/h) at nominal pressure [T].
- **Leaking cistern (toilet):**
  - Water leaks continuously from the cistern into the bowl at rate q_r.
  - When the level in the cistern has dropped by V_trig, the float valve opens and draws this volume from the network within t_fill [V: V_trig, t_fill].
  - Result: the vessel sees **periodic demand pulses**. Period V_trig / q_r, mean flow q_r.
  - These pulses are the hypothesised signal for telling leak types apart [V].

### 2.6 Building demand
- Number of apartments N_d [V] and people per apartment [V].
- **Use per person: 146 L/day** [K, secondary source]. A value from the 2021 data of the General Directorate of Water Management for cities, excluding losses ([Ekonomi Gazetesi, 26.03.2026](https://www.ekonomigazetesi.com/surdurulebilir-ekonomi/su-karnesinin-en-buyuk-kirigi-su-kaybi-75544)).
- **Event types:** tap, flush (cistern refill), shower. A flow and duration distribution for each [V].
- **Hourly event rate:** λ(t), a profile with morning and evening peaks [V]. Between 02:00 and 05:00, λ is small but not zero [V].

---

## 3. Emulating the Modbus output

The simulation produces data that **resembles a real Modbus reading**, not ideal values.

| Step | Rule | Source |
|---|---|---|
| Internal time step | dt_sim = 0.1 s | [V] |
| Polling interval | **Δt_poll = 1 s** (parameter) | [V] |
| Pressure | True p + sensor noise (σ is a parameter), then **quantised to 0.1 bar** | Resolution [K: register 40026], noise [V] |
| Running bit | Pump state at the time of reading (0/1) | [K: 40033 bit 3] |
| Start counters | **Cumulative** UINT32. +1 at each start (system and per pump). | [K: 40077, 40081] |
| Operating hours | **Cumulative**, floor(total run time / 3600 s) | [K: 40097, 1 h resolution] |
| powerInput | Integer W | [K: CIF input reg. 4] |
| speed | Integer rpm | [K: CIF input reg. 7] |
| flow (calculated) | Q_pump quantised to 0.1 m³/h. 0 when the pump is stopped. | Resolution [K], 0 when stopped [V] |

### CSV schema (shared with the test rig)

| Column | Type | Level | Description |
|---|---|---|---|
| `timestamp` | ISO 8601 | 1 | Time of reading |
| `pressure_bar` | float, 0.1 steps | 1 | System pressure |
| `pump1_running` | 0/1 | 1 | Running bit |
| `system_starts_total` | int | 1 | System start counter |
| `pump1_starts_total` | int | 1 | Pump 1 start counter |
| `pump1_hours_total` | int | 1 | Pump 1 operating hours |
| `power_w` | int | 2 | Electrical power |
| `speed_rpm` | int | 2 | Speed |
| `flow_calc_m3h` | float, 0.1 steps | 2 | Calculated flow |
| `gt_leak_lph` | float | simulation only | True leak rate (label) |
| `gt_leak_type` | none / reservoir / pipe | simulation only | Leak type (label) |
| `gt_demand_lph` | float | simulation only | True demand (label) |

Columns starting with `gt_` exist only in simulation; they are not used in real data or as model input.

**Note on matching the test rig:**
- The rig will use a current sensor.
  - **INA219** measures voltage and current together, so `power_w` is computed directly as **P = V · I**.
  - **ACS712** measures only current. In that case the approximation P ≈ V_nom · I is used and marked "approximate".
- If the small DC pump on the rig has no speed information, `speed_rpm` is left empty.
- For `flow_calc_m3h`, if the rig has a flow meter its value is written quantised to 0.1 m³/h; otherwise it stays empty.

---

## 4. Scenarios

| Code | Leak | Leak rates [V] | Purpose |
|---|---|---|---|
| L0 | None | 0 | Measure the false alarm rate |
| LR | Leaking cistern | 2, 5, 10, 20 L/h | Periodic refill pulses |
| LP | Pipe leak (orifice) | 2, 5, 10, 20, 50 L/h (at nominal pressure) | Continuous, pressure-dependent leak |
| **S-ARG** | Pipe, 5 L/h | 5 L/h | Show the argument in §0 |

**S-ARG outputs:** L0 and LP-5 are compared over the same night window (02:00–05:00).
1. Share of time the pump runs. Expected: low in both.
2. Mean `flow_calc_m3h` over the night vs. the true leak rate. Expected: calculated flow is either zero or the pump's filling flow; neither shows the leak.
3. Distribution of T_off. Expected: a long or single stop in L0, cycles repeating at ~ΔV/Q in LP-5.
4. The flow estimated as Q̂ = ΔV / median(T_off) vs. the true flow.

Each scenario is run separately in **SC and SCe mode**. The simulation covers 14 days and is run with several random seeds [V]. Building parameters are drawn at random from set ranges in each run [V].

### Starting parameters for the MVP (all [V], to be updated with rig or real data)

| Parameter | Value |
|---|---|
| V0 (vessel volume) | 24 / 50 / 100 L |
| p0 (pre-charge pressure) | p_on − 0.2 bar |
| SC thresholds | p_on = 3.0 bar, p_off = 4.0 bar |
| SCe | p_set = 4.0 bar, Δp_on = 0.5 bar |
| Zero-flow test | Q_zf = 30 L/h, T_zf = 60 s, t_follow = 30 s |
| Q_nom | 2 m³/h |
| η_tot | 0.45 |
| P_standby | 5 W |
| Building | N_d = 12, 3 people/apartment |
| Cistern | V_trig = 0.5 L, t_fill = 10 s |
| Sensor noise | σ_p = 0.02 bar |

---

## 5. Model: input, output, method

**Input:** A one-night window (default 01:00–05:00 [V]).
- Level 1: `pressure_bar`, `pump1_running`, counters.
- Level 2: Level 1 plus `power_w`, `speed_rpm`, `flow_calc_m3h`.

**Intermediate features:**
- Cycle list: T_on, T_off, pressure at start and stop for each cycle.
- Selecting cycles without use: irregular short T_offs and pressure jumps are filtered out.
- Additionally in Level 2: mean power while the pump runs and a flag for continuous running all night.

**Output:**

| Output | Definition |
|---|---|
| `leak_lph` | Estimated leak rate (L/h) |
| `leak_type` | none / reservoir / pipe |
| `cost_tl_month` | Estimated monthly cost (TL/month) |
| `confidence` | Confidence score (from the number and spread of clean cycles) |

**MVP method:**
1. **Physics-based estimator over several nights:**
   - Legitimate night use (flush, tap) **shortens** a T_off and never lengthens it. The median of a single night can therefore overstate the leak.
   - The estimate uses the clean cycles of the **last K nights** (default K = 7 [V]):
     - **Main estimator:** An upper percentile of the T_off distribution (e.g. the 90th [V]) or the mean of the m longest cycles [V]. **Q̂ = ΔV / T_off,upper**
     - **Distribution check:** With a leak, T_off values form a narrow peak around ΔV/Q. Usage events create a scattered tail to the left of it. The position and width of the peak go into the confidence score.
   - ΔV is computed from the installation parameters (V0, p0, thresholds). If these are unknown, it is calibrated from the cycles of a night without a leak [V].
   - An extra check for S-ARG: the errors of the single-night median and the K-night upper percentile are compared as the rate of night use increases.
2. **Type classifier (rule-based):**
   - Cistern leak: a regular period in the T_off series and short pulses of pressure drop.
   - Pipe leak: smooth, repeating T_off.
   - No leak: no cycles, or T_off > threshold.
3. **Large leak mode:** If the pump runs continuously all night, the leak rate is estimated from `flow_calc` and power in Level 2. In Level 1 only a "large leak" flag is given.

**Advanced:** Gradient boosting and a sequence model over the cycle series are trained on simulated data. Domain randomisation is applied and the model is validated on the rig. Changepoint detection over weeks is added.

---

## 6. Success metrics

| Metric | Definition |
|---|---|
| **Smallest detectable leak** | Smallest leak rate (L/h) that reaches 90% detection with at most 1 false alarm a month (in L0) |
| **Flow estimation error** | MAE (L/h) and MAPE for `leak_lph`, separately for LR and LP |
| **Type classification** | Macro-F1 and confusion matrix over 3 classes |
| **Detection delay** | Number of nights from the start of the leak to the first correct alarm |
| **Level 2 contribution** | Difference in MAE between Level 1 and Level 1+2 |
| **S-ARG** | Error of the `flow_calc`-based and T_off-based estimates, side by side |

Metrics are measured in simulation on a test set separated by building parameters and random seeds. There is no target number; a baseline will be measured first.

---

## 7. Cost (TL/month)

**cost_tl_month = leak_lph × 24 × 30 / 1000 × (water_price + wastewater_price)**

- **Default unit prices:** İSKİ residential tariff, January 2026. Water **35.26 TL/m³**, wastewater **17.62 TL/m³**.
  - Source: [İSKİ statement, Cumhuriyet, 12.05.2026](https://www.cumhuriyet.com.tr/turkiye/iski-den-su-elektrikten-pahali-iddialarina-yanit-2503278).
  - In İSKİ's sample bill, wastewater is also charged per m³ [K].
- Prices change over time, so they are kept as a **parameter**. VAT and other taxes excluded.
- The prices are from the first month of 2026. The current tariff must be checked on iski.gov.tr before the demo.
- Tiered discounts such as the basic water right discount are not included in the leak calculation [V].
- **Example** [T]: 5 L/h leak → 3.6 m³/month → 3.6 × 52.88 = **≈190 TL/month**.

---

## 8. Notes and risks

- **Two metrics that must not be confused in the presentation:**
  - The Ministry's **33.54%** is the **water loss** rate ([Ministry of Agriculture and Forestry SYGM, 04.12.2022](https://tarimorman.gov.tr/SYGM/Haber/1076/Bugun-Dunya-Su-Kayiplari-Gunu)).
  - **46%** is the **non-revenue water** rate attributed to TÜİK. It could not be confirmed from the TÜİK bulletin.
  - Non-revenue water also includes uses that are authorised but not billed. They are different metrics.
  - Moreover, V1 targets leaks inside the building, **after** the meter. Such a leak reaches the customer's bill and does not count in the network loss statistics.
- **Confounders (to be modelled in Advanced):**
  - Loss of vessel pre-charge pressure: ΔV shrinks and cycles get shorter, which looks like a leak.
  - Check valve leak: water in the vessel flows back through the pump.
  - Legitimate night use.
  - Temperature-related expansion.
- **Real behaviour of SCe:** The parameters of the zero-flow test are unknown. The SCe model in the MVP is an approximation and cannot be validated without data from a real unit.
- **Vessel:** It was not verified whether the pressure vessel is standard on SiBoost2.0 Smart Helix VE. If there is none, or it is very small, T_off becomes very short and the sensitivity of the method changes.
