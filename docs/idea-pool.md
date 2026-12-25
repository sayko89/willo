# Idea Pool

**Rules:**
- Data references are the source numbers in `docs/datasets.md` (#n).
- Wilo product information was verified on 2026-11-17 by opening the product pages. Where no page was verified, it says "generic pump".
- Metrics are given as definitions. No target numbers are written, because a target should only be set after a baseline has been measured.

## Wilo products used

| Product | Verified feature | Source |
|---|---|---|
| Wilo-SiBoost Smart Helix VE | Pressure boosting unit. 2–4 parallel Helix VE pumps, each with an integrated frequency converter (25–60 Hz). 4–20 mA pressure sensor on the discharge side, pressure sensor on the suction side, dry-run detection. | [wilo.com](https://wilo.com/gb/en/Products/en/application/wilo-siboost-smart-helix-ve?page=2) |
| Wilo-Rexa SUPRA | Submersible wastewater pump. Leak detection in the seal and leakage chamber, optional vibration and bearing temperature monitoring. Ethernet connection via Wilo-DDI, ModBus/TCP and OPC UA support. | [wilo.com](https://wilo.com/gb/en/Products/en/products-expertise/wilo-rexa-supra?t=0) |
| Wilo-Rexa SOLID | Smart wastewater pump. Clog detection algorithm, self-cleaning, external Wilo-EFC frequency converter. Winding temperature, leak and vibration monitoring via DDI, data logger. | [wilo.com](https://wilo.com/ng/en/Catalogue/en/products-expertise/wilo-rexa-solid) |
| Wilo-Actun ZETOS | Raw water intake and well pump. Uses: municipal network, drinking water, agriculture and irrigation. The page mentions no monitoring or sensor option. | [wilo.com](https://wilo.com/us/en_us/Products/en/products-expertise/wilo-actun-zetos) |

**Scale for the link to Wilo:**
- **Direct:** The idea uses the pump's own sensor data or changes how the pump is controlled.
- **Indirect:** The idea uses system data that affects pump operation.
- **None.**

---

## 1. Water Supply

### A1. Dam level forecast (Istanbul)
- **Problem:** In dry periods, raw water intake and pumping are planned too late.
- **Data:** #9 (daily level per dam, 2000–2024), #10 (daily rainfall and consumption, 2011–2024). No login.
- **AI method:** LightGBM or SARIMAX with lagged rainfall and consumption features. Forecasts 7 and 30 days ahead.
- **Link to Wilo:** Indirect. Input for the operating plan of raw water intake pumps, e.g. [Wilo-Actun ZETOS](https://wilo.com/us/en_us/Products/en/products-expertise/wilo-actun-zetos).
- **Metric:** MAE (percentage points) on the test period. Baseline: "tomorrow equals today" (persistence).
- **Demo score: 5.** The data is small and clean and needs no login. A classic time series task.
- **Risks:**
  - The İBB series **end in February 2024**. The demo should be presented as a "backtest on the past".
  - The two files in #9 use different scales (0–1 ratio and %).

### A2. Daily water demand forecast for Istanbul
- **Problem:** If demand peaks (summer, holidays) are not known in advance, pumps run without a plan.
- **Data:** #10 (Istanbul's daily consumption, m³/day). #11 for a monthly cross-check.
- **AI method:** Gradient boosting. Features: calendar (day, month, holiday) and rainfall lags. Prophet for comparison.
- **Link to Wilo:** Indirect. Input for the daily schedule of boosting and lift pumps (generic pump).
- **Metric:** MAPE 1 and 7 days ahead. Baseline: the same day last week.
- **Demo score: 5.** A single series that gives quick results.
- **Risks:**
  - The İBB series **end in February 2024**.
  - #11 has a **~1000× unit difference** between before and after 2020, and the December 2019 value is abnormal. If #11 is used it must be normalised first.
  - `datasets.md` has no temperature data, so an important variable explaining the summer peak is missing.

## 2. Drinking Water Treatment

### B1. Classifying potability from water quality parameters
- **Problem:** Risky water could be flagged early, without waiting for the laboratory result.
- **Data:** #19. Needs a Kaggle account.
- **AI method:** Imputation followed by gradient boosting, with SHAP for explainability.
- **Link to Wilo:** None. I found no verified link to a treatment product (generic pump).
- **Metric:** ROC-AUC and F1.
- **Demo score: 4.** Technically easy but of little value.
- **Risks:**
  - It is not clear where or how the data was collected.
  - Missing values were added afterwards.
  - The jury may question how reliable the data is.

## 3. Distribution / Pressure Boosting

### C1. Leak detection in the network (SCADA pressure and flow)
- **Problem:** Leaks are noticed weeks later, causing water loss and wasted pump energy.
- **Data:** #3 BattLeDIM. Pressure, flow and level data for 2018–2019 with leak labels. The CSVs are about 190 MB. No login.
- **AI method:** A model that predicts the expected pressure for each sensor (regression or LSTM). An alarm is raised by applying CUSUM to the residual between actual and predicted values.
- **Link to Wilo:** Indirect. [Wilo-SiBoost Smart Helix VE](https://wilo.com/gb/en/Products/en/application/wilo-siboost-smart-helix-ve?page=2) already has a pressure sensor on the discharge side, which could serve as a leak indicator. The sensors in BattLeDIM, however, are network sensors, not pump sensors.
- **Metric:** Leak detection F1 and mean time to detection (hours). Accuracy is measured against the `2018/2019_Leakages.csv` files.
- **Demo score: 4.** Labels are ready. The number of sensors and sampling interval are not yet verified; the README must be read.
- **Risks:**
  - Locating the leak does not fit into 3 days. The scope must be limited to detection.

### C2. Optimising pump speed for pressure management
- **Problem:** At night, when demand is low, high pressure increases both leakage and energy use.
- **Data:** Simulation with #2 WNTR on the EPANET model from #1 or #3 (`L-TOWN.inp`).
- **AI method:** A surrogate model is learned from the simulation. Pump speed is then optimised under a minimum pressure constraint. Reinforcement learning (RL) is an alternative.
- **Link to Wilo:** **Direct.** Each pump in SiBoost Smart Helix VE has a 25–60 Hz frequency converter. The idea sets the speed of these pumps ([wilo.com](https://wilo.com/gb/en/Products/en/application/wilo-siboost-smart-helix-ve?page=2)).
- **Metric:** Simulated energy (kWh/day) and leak volume, compared with a fixed-speed scenario. The minimum pressure constraint must not be violated.
- **Demo score: 3.** Simulation, surrogate model and optimisation are three separate layers. Risky for 3 days.
- **Risks:**
  - It was not verified whether the L-TOWN model has a pump.

## 4. Pump health (applies to all stages)

### P1. Pump anomaly detection (vibration, current, pressure, flow)
- **Problem:** By the time a pump fault is noticed it is too late, leading to unplanned downtime and service costs.
- **Data:** #5 SKAB. 8 sensors from a circulation rig with a water pump, with `anomaly` and `changepoint` labels. No login.
- **AI method:** Comparison of Isolation Forest, an LSTM autoencoder and changepoint detection. The alarm threshold is calibrated on normal operating data.
- **Link to Wilo:** **Direct.**
  - [Wilo-Rexa SUPRA](https://wilo.com/gb/en/Products/en/products-expertise/wilo-rexa-supra?t=0) and [Wilo-Rexa SOLID](https://wilo.com/ng/en/Catalogue/en/products-expertise/wilo-rexa-solid) monitor vibration, temperature and leaks via DDI. The idea is an AI layer on top of these signals.
  - Knowledge of embedded systems and sensors is directly useful here.
- **Metric:** F1 for point anomalies, detection delay (seconds) for changepoints, and false alarms per month.
- **Demo score: 5.** The data is small, labelled and ready as CSV. A live stream simulation is easy in Streamlit.
- **Risks:**
  - **SKAB is GPL-3.0 licensed.** The data must not be put in the repository; it should be kept under `data/raw/` and fetched with a download script.
  - The test rig does not use a Wilo pump. Generalisation to real field data is not proven.

### P2. Early warning before pump failure (predictive maintenance)
- **Problem:** 7 failures in a year with no obvious pattern. A warning is needed before the failure.
- **Data:** #18. Data from a real water pump with 52 sensors. Needs a Kaggle account.
- **AI method:** Label the N hours before a failure as positive and classify (gradient boosting). Alternatively, an autoencoder trained only on normal data.
- **Link to Wilo:** **Direct** (pump data), but the pump's brand is unknown (generic pump).
- **Metric:** How many hours before the failure the warning comes (lead time), share of failures caught (out of 7) and number of false alarms.
- **Demo score: 4.** The data is real and tells a strong story. The label column was not verified, though, and 7 events are few for statistics.
- **Risks:**
  - **Licence "Unknown".**
  - A Kaggle login is needed.
  - Column names and label values were not verified.

### P3. Grading internal pump leakage
- **Problem:** Internal leakage lowers the pump's efficiency but is not visible from outside.
- **Data:** #6 UCI Hydraulic Systems. 2,205 cycles, `internal pump leakage` label with levels 0/1/2. No login.
- **AI method:** Statistical and FFT features are extracted from pressure, motor power and flow signals, then classified with random forest or gradient boosting.
- **Link to Wilo:** **Direct, but partial.** Rexa SUPRA has leak detection for the seal and leakage chamber ([wilo.com](https://wilo.com/gb/en/Products/en/products-expertise/wilo-rexa-supra?t=0)). The data, however, comes from a hydraulic oil circuit, not a water pump.
- **Metric:** Macro-F1 over 3 classes and a confusion matrix.
- **Demo score: 5.** The data is clean, CC BY 4.0 licensed and loads in one line with `ucimlrepo`.
- **Risks:**
  - The fluid is not water. It must be presented to the jury as "method transfer".

## 5. Wastewater Transport

### D1. Lift station pump control based on rainfall forecasts
- **Problem:** Wet well pumps react to the level. They do not empty the well before the rain starts, which leads to overflows and energy peaks.
- **Data:** #8 SWMM/pyswmm simulation, with #10 as rainfall input.
- **AI method:** Inflow is forecast (gradient boosting). The pump schedule is set in advance accordingly, with rules or MPC, and tested in a closed loop with pyswmm.
- **Link to Wilo:** **Direct.** Rexa SOLID runs with speed control through an external Wilo-EFC. Rexa SUPRA can be integrated via DDI with ModBus/TCP and OPC UA ([SOLID](https://wilo.com/ng/en/Catalogue/en/products-expertise/wilo-rexa-solid), [SUPRA](https://wilo.com/gb/en/Products/en/products-expertise/wilo-rexa-supra?t=0)).
- **Metric:** Overflow volume (m³) and pump energy (kWh), compared with conventional level control.
- **Demo score: 3.** `datasets.md` has no ready SWMM model, so a sample wet well model must be built from scratch.
- **Risks:**
  - #10 **ends in 2024**, but this is sufficient as simulation input.
  - The model will be synthetic.

## 6. Wastewater Treatment

### E1. Forecasting effluent quality of a treatment plant
- **Problem:** Effluent BOD and COD are measured late, so exceeding the discharge limit is noticed afterwards.
- **Data:** #7 UCI Water Treatment Plant. 527 days, 38 variables. No login. #14 for context.
- **AI method:** Regression of effluent BOD, COD and suspended solids from inlet and intermediate measurements. Clustering to find plant states.
- **Link to Wilo:** None or indirect (generic pump). There is no verified link to a treatment product.
- **Metric:** MAE and R² for effluent parameters, share of limit exceedances caught.
- **Demo score: 4.** The data is very small and quick to work with.
- **Risks:**
  - The data is from 1993 and from a single plant.
  - 527 samples are few for generalisation.

## 7. Irrigation / Reuse

### F1. Analysis of irrigation water needs in parks
- **Problem:** Green areas are watered on a fixed plan, regardless of rainfall.
- **Data:** #15 (yearly irrigation water, 2017–2025, 9 rows) and #10 (rainfall).
- **AI method:** Simple regression or a rule-based model.
- **Link to Wilo:** Indirect. The [Wilo-Actun ZETOS](https://wilo.com/us/en_us/Products/en/products-expertise/wilo-actun-zetos) page lists agriculture and irrigation as uses.
- **Metric:** Water saved (m³) in a rainfall-adjusted scenario.
- **Demo score: 2.** 9 yearly points are not enough to train a model. There is no daily irrigation data.
- **Risks:**
  - Insufficient data.
  - #10 **ends in 2024**.

## 8. Flood Prevention

### G1. A fast surrogate model for urban flooding (SWMM emulator)
- **Problem:** Physical simulation is slow, so a risk map cannot be produced quickly while it is raining.
- **Data:** Rainfall scenarios are generated with #8 SWMM, using #10 for a realistic rainfall profile.
- **AI method:** A surrogate model (gradient boosting or MLP) that learns the mapping from rainfall to node flood volume from many SWMM runs.
- **Link to Wilo:** Indirect (generic pump). No stormwater pump station product was verified.
- **Metric:** Flood volume error (MAE) of the surrogate relative to SWMM, and the speed-up factor.
- **Demo score: 3.** Building the SWMM model and generating scenarios takes time.
- **Risks:**
  - #10 **ends in 2024**.
  - The model is synthetic.

---

## The 3 strongest ideas

**Selection criteria:**
- The demo score must be ≥4 and the link to Wilo "Direct".
- In a tie, an idea that uses Turkish data is preferred.
- Exactly 3 ideas meet the criteria. None of them uses Turkish data.

| | P1. Pump anomaly detection | P3. Internal pump leakage | P2. Early failure warning |
|---|---|---|---|
| Data | #5 SKAB | #6 UCI Hydraulic | #18 Kaggle pump |
| Login | No | No | **Kaggle account** |
| Labels | anomaly + changepoint | pump leakage 0/1/2 | 7 failures (column not verified) |
| Licence | GPL-3.0 (data must stay outside the repo) | CC BY 4.0 | **Unknown** |
| Fluid | Water | Hydraulic oil | Water |
| AI | Isolation Forest / AE / changepoint | Feature extraction + classification | Pre-failure window classification |
| Wilo product | Rexa SUPRA / SOLID (DDI: vibration, temperature, leak) | Rexa SUPRA (seal leak detection) | generic pump |
| Metric | F1, detection delay, false alarms | macro-F1 | Lead time, share of failures caught, false alarms |
| Demo score | 5 | 5 | 4 |
| Main risk | The test rig is not a real site | Oil, not water | Unclear licence, only 7 events |

**Note:** The criteria lead to three ideas that are all about pump health. For a more varied set, the two best candidates outside the criteria are:
- **A2 (demand forecast):** Score 5, uses Turkish data, but the link to Wilo is indirect.
- **C1 (leak detection):** Score 4, but the link to Wilo is indirect.
