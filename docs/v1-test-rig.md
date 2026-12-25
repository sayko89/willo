# V1 Physical Test Rig

Status: design phase, firmware not written. Date: 2026-11-17.

**Marks:** [K] sourced · [V] assumption · [T] derived (my calculation).

**Purpose:** To imitate the on-off cycle of a building booster pump with a small 12 V pump. On this rig we will:
1. Produce data with **the same CSV columns** as the simulation.
2. Measure the leak rate against its true value (ground truth) **by weighing**.
3. Test the argument in `v1-simulation-design.md` §0, "the leak shows in T_off", on real hardware.

---

## 1. Choice of main components and reasons

### 1.1 Pump: 12 V diaphragm pump with built-in pressure switch
Suggested model: **SEAFLO SFDP1-012-035-21** (21 series).

| Property | Value | Source |
|---|---|---|
| Voltage | 12 V DC | [K] [Jinbo Marine 21 series](https://www.jinbomarine.com/Diaphragm-Pump-21-Series-DC), [idefix product page](https://www.idefix.com/seaflo-hidrofor-pompasi-12v-43-ldk-35-psi-p-21696730) |
| Open flow | 4.3 L/min | [K] same sources |
| Cut-out pressure | 35 psi ≈ 2.41 bar | [K] |
| Restart pressure | 25 ± 5 psi ≈ 1.72 ± 0.34 bar | [K] Jinbo Marine |
| Maximum current | 4.0 A | [K] |
| Fuse | 6.0 A | [K] Jinbo Marine |
| Pressure switch | Built in | [K] |

- The Jinbo Marine page does not mention SEAFLO. The model number and values match the SEAFLO product page on idefix.
- **Operating power:** 12 V × 4.0 A = **48 W** (maximum) [T].
- **Hysteresis:** 2.41 − 1.72 ≈ **0.69 bar** [T]. With the 0.1 bar steps of Modbus this is only ~6–7 steps, a good case for testing the effect of quantisation.
- The restart pressure has a tolerance of ±0.34 bar [K]. ΔV must therefore be **calibrated from data**, not taken from the product values (simulation document §5).

### 1.2 Pressure vessel (accumulator)
Suggested model: **SEAFLO 0.75 L diaphragm accumulator** (AT07512501).

| Property | Value | Source |
|---|---|---|
| Volume | 0.75 L | [K] [Cactus Navigation](https://www.cactusnav.com/seaflo-at07512501-pressurised-accumulator-water-tank-075l-p-33915.html) |
| Factory pre-charge | 10 psi (0.7 bar) | [K] |
| Maximum pressure | 125 psi (8.6 bar) | [K] |
| Connection | 1/2" MNPT, car tyre valve for air | [K] |

- The pre-charge will be set ~0.2 bar below the pump's start pressure [V]. The search showed a rule of "3 psi below the start pressure", but I could not confirm it in the product's own instructions.
- **Water that can be drawn from the vessel (ΔV), by Boyle's law** [T]: with p0 = 1.5 bar(g), p_on = 1.72 bar(g), p_off = 2.41 bar(g) and an atmospheric pressure of 1.013 bar
  ΔV = 0.75 L × 2.513 × (1/2.733 − 1/3.423) ≈ **0.14 L**.
- **Expected stop time** T_off ≈ ΔV / Q_leak [T]:
  - 2 L/h → ~250 s
  - 5 L/h → ~100 s
  - 20 L/h → ~25 s
  - 50 L/h → ~10 s
- **Conclusion:** A 1 s polling interval is enough for small leaks. At 50 L/h, T_off falls to ~10 s and the error grows. For this range a larger vessel (e.g. 2 L) should be kept as an **option** [V].

### 1.3 Power measurement: INA226 (instead of INA219 and ACS712)

| Option | Capacity | For this pump | Source |
|---|---|---|---|
| INA219 (Adafruit board) | ±3.2 A (0.1 Ω shunt), up to 26 V, 12 bit | **Not enough.** The pump's maximum current is 4.0 A, above the limit. | [K] [Adafruit](https://learn.adafruit.com/adafruit-ina219-current-sensor-breakout), [TI INA219](https://www.ti.com/document-viewer/INA219/datasheet/specifications) |
| ACS712-05B | ±5 A, 185 mV/A, 5 V supply | The current range is enough, but it **does not measure voltage**. Power is only approximate, P ≈ V_nom·I. The analog output also needs an ADC channel. | [K] Allegro datasheet values, via a search summary; I did not open the PDF ([copy](https://components101.com/sites/default/files/component_datasheet/ACS712%2030a%20range%20current%20sensor%20datasheet.pdf)) |
| **INA226 + 10 mΩ shunt** | 0–36 V, 16 bit, ±81.92 mV shunt input, I²C, 16 addresses | **Chosen.** Measures voltage and current together, giving P = V·I directly. | [K] [TI INA226](https://www.ti.com/product/INA226). ±81.92 mV and 2.5 µV LSB: [K] TI datasheet table (via a search summary). |

With a 10 mΩ shunt [T]:
- Full-scale current 81.92 mV / 10 mΩ = **8.19 A**. This leaves headroom for the starting current.
- Current resolution 2.5 µV / 10 mΩ = **0.25 mA**.
- Power dissipated in the shunt at 4 A: 4² × 0.01 = **0.16 W**.

**Caution:** Some INA226 boards on the market come with a 0.1 Ω (R100) shunt. Full scale is then ~0.82 A and the board **is not enough** [T]. When buying, check that the shunt is **R010 (10 mΩ)** and replace it if necessary [V].

**Matching the simulation:** P = V_bus × I from the INA226 is written to the `power_w` column as an integer in W. This imitates the 1 W resolution of the Modbus `powerInput` register. Raw current and voltage are stored in rig-only columns (§4).

### 1.4 Pressure: analog sensor + ADS1115
**Sensor:** Analog liquid pressure sensor with 0.5–4.5 V output, 5 V supply and G1/4 thread. Example: DFRobot SEN0257.

| Property | Value | Source |
|---|---|---|
| Range | 0–1.6 MPa (16 bar) | [K] [DFRobot wiki](https://wiki.dfrobot.com/Gravity__Water_Pressure_Sensor_SKU__SEN0257) |
| Output | 0.5–4.5 V | [K] |
| Accuracy | 0.5–1% FS (0.5% at 0–55 °C) | [K] |
| Response time | < 2 ms | [K] |

**ADC: ADS1115.** 16 bit, 8–860 SPS, PGA ±0.256 V – ±6.144 V, supply 2.0–5.5 V, 4 selectable I²C addresses [K: [TI ADS1115](https://www.ti.com/product/ADS1115)].

**Resolution comparison** [T]:

| Step | Value |
|---|---|
| Sensor slope | 4 V / 16 bar = 0.25 V/bar |
| Voltage divider | 10 kΩ / 20 kΩ, ×0.667. A 4.5 V output becomes 3.0 V, which is safe because the ADS1115 is supplied at 3.3 V [V: design choice]. |
| ADS1115 LSB (PGA ±4.096 V) | 4.096 / 32768 = 125 µV |
| LSB at the sensor | 125 µV / 0.667 = 187.5 µV, i.e. **≈ 0.00075 bar** |
| Modbus quantisation | **0.1 bar**, i.e. ~130 times coarser |
| Absolute accuracy of the sensor | 0.5–1% × 16 bar = **±0.08–0.16 bar** |

**Conclusion:**
- ADC resolution is not a problem. The limit is the **absolute accuracy of the sensor**, which is of the same order as the 0.1 bar step of Modbus.
- The rig records raw pressure at high resolution, while the `pressure_bar` column is quantised to 0.1 bar in software. "Real Modbus" and "ideal sensor" can then be compared on the same data.
- Pressure on the rig is in the 1.7–2.4 bar range. A 16 bar sensor uses ~15% of its full scale there. If possible, a sensor with a 0–0.5 MPa range should be preferred [V: I did not verify that such a model is available in Türkiye].
- The sensor is ratiometric, i.e. its output depends on the supply voltage [V: not verified in the datasheet]. The 5 V rail is therefore also measured through a divider on channel A1 of the ADS1115, and readings are corrected accordingly.

### 1.5 True leak rate: weighing
- Water from the leak valve is collected in a container on a **load cell + HX711**.
- HX711: 24 bit, 10 or 80 SPS, gain 32/64/128 [K: search summary; [copy of the Avia HX711 datasheet](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/73/HX711.pdf), I did not open the PDF].
- Load cell 5 kg, container 3–4 L [V].
- **Calculation:** Q_true [L/h] = slope(mass [g], time [s]) × 3.6 / ρ. ρ ≈ 1 kg/L [V]. The slope comes from a linear regression over a sliding window.
- **Sensitivity** [T]:
  - 2 L/h = 0.56 g/s, ~333 g in 10 minutes.
  - 50 L/h = 13.9 g/s; a 3 L container fills in ~3.6 minutes. Long experiments require emptying it.
- **Calibration:** With known weights, or with water bottles weighed on a kitchen scale.
- **No cheap flow sensor is used.** They are not reliable in the 2–50 L/h range.

---

## 2. Leak and usage scenarios in hardware

| Scenario (code in the simulation) | Hardware | True value |
|---|---|---|
| L0, no leak | All valves closed | Weighing slope ≈ 0 |
| LP, pipe leak | **Needle valve** (fine adjustment). The flow at each setting is measured by weighing. | Weighing slope |
| LR, leaking cistern | 12 V normally closed **solenoid valve S1**. The ESP32 gives periodic pulses (period V_trig / q_r, duration t_fill). The water goes to the scale. | Weighing slope + pulse times |
| Legitimate night use (flush) | **Solenoid valve S2**, opened briefly at random times. The water returns to the supply bucket, not to the scale. | S2 opening log |
| Normal use | Manually opened ball valve ("tap"), returns to the supply bucket | Manual note |

The `gt_leak_type` column is filled in from the test protocol: none, pipe or reservoir.

---

## 3. Connection diagram

### 3.1 Hydraulic
```
[Supply bucket] → (strainer) → PUMP inlet
PUMP outlet → T1 ─┬─ ACCUMULATOR 0.75 L
                  └─ T2 ─┬─ PRESSURE SENSOR (G1/4)
                         └─ MANIFOLD ─┬─ Needle valve ──────→ hose → [SCALE CONTAINER]  (LP)
                                      ├─ Solenoid S1 (NC) ──→ hose → [SCALE CONTAINER]  (LR)
                                      ├─ Solenoid S2 (NC) ──→ hose → [Supply bucket]    (flush)
                                      └─ Ball valve ────────→ hose → [Supply bucket]    (tap)
```
- Pump hose connection 3/8" [K]. Accumulator 1/2" MNPT [K]. An adapter is needed between them.
- All joints need PTFE tape. The rig must work **without a leak of its own**; the first test confirms this with L0.

### 3.2 Electrical
```
12 V supply (adapter or battery)
  (+) → FUSE 6 A → INA226 VIN+ ; INA226 VIN− → PUMP (+)
                                  INA226 VBUS → VIN− (load-side voltage)
  (−) → PUMP (−) → common GND
  (+) → Buck converter 12→5 V → 5V rail
        5V → ESP32 VIN, pressure sensor (red)
  (+) → S1 (+), S2 (+) ; S1 (−) → MOSFET Q1 drain ; S2 (−) → MOSFET Q2 drain
        Antiparallel flyback diode across each solenoid coil (1N4007 or Schottky)

ESP32 3V3 → INA226 VCC, ADS1115 VDD, HX711 VCC
ESP32 GND → GND of all (common)

I²C:   GPIO21 (SDA), GPIO22 (SCL) → INA226 (0x40) + ADS1115 (0x48, ADDR=GND)
ADS1115 A0 ← divider (10k top / 20k bottom) ← pressure sensor signal (yellow)
ADS1115 A1 ← divider (10k / 20k) ← 5V rail
HX711:  DT → GPIO16, SCK → GPIO17 ; E+/E−/A+/A− → load cell
MOSFET: GPIO25 → 100 Ω → Q1 gate (pulled to GND with 100 kΩ)
        GPIO26 → 100 Ω → Q2 gate (pulled to GND with 100 kΩ)
        Q1, Q2 logic-level N-MOSFET, source → GND
```
- Pin choices and I²C addresses are [V]. Module addresses depend on the A0/A1/ADDR pins and must be checked for the module bought.
- Current path: the 12 V supply must have headroom for the pump's 4 A maximum and the solenoids (e.g. ≥ 6 A) [V].
- **Safety:**
  - Electronics must be above the water side and outside the drip tray.
  - The fuse must be on the pump's supply line.
  - Do not touch the 12 V line with wet hands.

---

## 4. Sampling and logging

| Source | Internal sampling | Note |
|---|---|---|
| INA226 (V, I) | 10 Hz [V] | To catch start and stop times precisely |
| ADS1115 (pressure, 5 V) | 10 Hz [V] (ADC at 128 SPS, averaged) | |
| HX711 | 10 SPS [K: selectable rate] | At the lower rate, 50/60 Hz mains noise is suppressed [K: Adafruit HX711 page, search summary] |
| Log (CSV row) | **1 Hz** [V] | Same as Δt_poll = 1 s in the simulation |

- **Imitating Modbus:** At the start of each second, **instantaneous** values are written, not averages.
  - `pump1_running` = power_w > P_threshold. P_threshold ≈ 5 W [V], tuned with L0 data.
  - Start counters are derived **cumulatively** from the 0-to-1 transitions of `pump1_running`.
  - `pump1_hours_total` = floor(total run time / 3600 s). It stays 0 in short experiments, which is expected.
- **Timestamp:** Data is sent to a laptop over the serial port, and a Python logger on the laptop adds the timestamp. SD card and NTP are left for the Advanced phase [V].

### CSV schema (same columns as the simulation)

| Column | Where it comes from on the rig |
|---|---|
| `timestamp` | Laptop clock (ISO 8601) |
| `pressure_bar` | ADS1115 → bar → **quantised to 0.1 bar** |
| `pump1_running` | power_w > P_threshold |
| `system_starts_total` | Cumulative number of starts (same as pump1 with a single pump) |
| `pump1_starts_total` | Cumulative number of starts |
| `pump1_hours_total` | floor(run time / 3600) |
| `power_w` | INA226 V × I, integer W |
| `speed_rpm` | **Empty.** The DC diaphragm pump has no speed measurement. |
| `flow_calc_m3h` | **Empty.** No cheap flow meter is used; there is no equivalent of Wilo's calculated flow. |
| `gt_leak_lph` | From the weighing slope (L/h) |
| `gt_leak_type` | From the test protocol: none / pipe / reservoir |
| `gt_demand_lph` | Calibrated S2 flow while S2 is open, 0 while closed |

**Extra columns for the rig only** (prefix `rig_`, not model inputs):
`rig_pressure_raw_bar`, `rig_bus_v`, `rig_current_a`, `rig_mass_g`, `rig_v5_rail`, `rig_s1_open`, `rig_s2_open`, `rig_run_edge_ms` (start/stop time caught at 10 Hz).

---

## 5. Test protocol (draft)

1. **Calibration:**
   - Scale, with known weights.
   - Pressure sensor, against a reference gauge [V].
   - INA226, with a multimeter.
   - Accumulator pre-charge pressure, with a tyre gauge.
2. **Tightness (L0):** All valves closed for ≥ 30 min [V]. The weighing slope must be zero, and the expected behaviour is "no starts or very few".
3. **LP:** Needle valve at 4–5 settings, ≥ 30 min each [V]. Target range ~2–50 L/h.
4. **LR:** S1 pulses with 2–3 different periods.
5. **Night use:** The LP and LR tests are repeated while S2 opens at random. This tests the robustness of the multi-night estimator.
6. **Analysis:** Q̂ = ΔV / T_off,upper is compared with gt_leak_lph, using the same code as the simulation.

---

## 6. Parts list (product types available in Türkiye)

A price is given only where there is a verified seller link.

| # | Product type | Qty | Note |
|---|---|---|---|
| 1 | 12 V diaphragm booster pump with pressure switch (caravan/boat type), e.g. SEAFLO SFDP1-012-035-21 | 1 | [idefix](https://www.idefix.com/seaflo-hidrofor-pompasi-12v-43-ldk-35-psi-p-21696730): 1,218.80 TL (discounted price seen on the page on 2026-11-17) |
| 2 | Diaphragm pressure accumulator, 0.75 L (option: 2 L) | 1 | No seller link in Türkiye was verified |
| 3 | ESP32 development board (DevKit) | 1 | |
| 4 | INA226 current/voltage/power module, **R010 (10 mΩ) shunt** | 1 | Check the shunt value when buying |
| 5 | ADS1115 16-bit ADC module | 1 | |
| 6 | Analog liquid pressure sensor 0.5–4.5 V, G1/4 (preferably 0–0.5 MPa, otherwise 0–1.6 MPa) | 1 | |
| 7 | HX711 module + 5 kg load cell (+ weighing plate) | 1 | |
| 8 | 12 V normally closed mini solenoid valve | 2 | |
| 9 | Logic-level N-MOSFET module (or MOSFET + resistor), flyback diode | 2 | |
| 10 | Needle valve (1/4") | 1 | |
| 11 | Ball valve (1/4" or 3/8") | 1 | |
| 12 | T fitting, 3/8" hose barb, 1/2"–G1/4 adapters, PTFE tape, clear hose | Set | |
| 13 | 12 V adapter (≥ 6 A) or 12 V battery + 6 A blade fuse and fuse holder | 1 | |
| 14 | 12 V → 5 V buck converter | 1 | |
| 15 | Resistors (10 kΩ, 20 kΩ, 100 Ω, 100 kΩ), breadboard or perfboard, jumper wires | Set | |
| 16 | Bucket (supply), 3–4 L collection container, drip tray | Set | |
| 17 | Tyre gauge (for setting the pre-charge), known weights | 1 | |

---

## 7. Risks

- **The pump's own pressure switch:** Its hysteresis and dead band differ from Wilo SC2.0 control. The rig imitates SC (two-point) mode; it **does not imitate the zero-flow test of SCe.**
- **Starting current surge:** We do not know its value. The INA226 has a full scale of 8.19 A, but if the surge exceeds it, the reading saturates. At 10 Hz sampling the surge may be missed anyway.
- **Small vessel:** With ΔV ≈ 0.14 L, T_off becomes very short for large leaks. This is why the 2 L option is kept.
- **Internal leak of the pump:** The check valve of a diaphragm pump may not be fully tight. The L0 test reveals this.
- **Sensor accuracy:** 0.5–1% FS is of the same order as the 0.1 bar step of Modbus. This is where a method based on timing rather than absolute pressure has the advantage.
