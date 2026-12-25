# Idea Pool v2: starting from the problem

**Main criterion:** The jury will look most at originality.
- P1 (pump anomaly detection with SKAB, see `idea-pool.md`) stays as a technical backup.
- All links were opened and verified on 2026-11-17. Sources I could not open are marked "could not be verified".
- `#n` numbers refer to the sources in `docs/datasets.md`.

**What the scores mean:**
- **Originality (1–5):** Based on how many similar studies or products appeared in the search results. 5 means I found nothing similar. "I found nothing" does not mean nothing exists.
- **Link to Wilo:**
  - Direct: the idea uses the pump's own data or control.
  - Indirect: the idea affects pump operation.
- **Demo (1–5):** Can a working demo be built in 3 days?

---

## 1. Real but overlooked water problems in Türkiye

| # | Problem | Evidence |
|---|---|---|
| T1 | **Water loss in the network is far above the legal target.** *(Update 2026-11-17: 46% could not be confirmed from the TÜİK bulletin. The official figure is the Ministry's 33.54% water loss rate, see `v1-validation.md` c.)* Non-revenue water was 46% in 2024 (47.9% in 2023). The rate is based on a TÜİK survey covering 1,391 municipalities. The legal target for metropolitan and provincial municipalities is at most 30% by 2023 and at most 25% by 2028. | 46%: a newspaper column citing TÜİK 2024 data; I could not open the TÜİK bulletin itself ([İstiklal, 22.09.2025](https://www.istiklal.com.tr/yazarlar/kentsel-su-sisteminde-kayip-ve-kacaklari-1063570h)). Targets: [Ministry of Agriculture and Forestry Circular 2021/47](https://www.tarimorman.gov.tr/Duyuru/1461/Icme-Suyu-Sistemlerinde-Su-Kayiplarinin-Azaltilmasina-Yonelik-Is-Termin-Plani-Genelgesi-Yururluge-Girmistir) |
| T2 | **Nobody owns leaks inside apartment buildings.** Booster pump plumbing can count as a common area. It must first be established whether the leak comes from common or apartment plumbing. Disputes go to court for an expert examination. | [FFK Partner Hukuk, 2026 guide](https://www.ffkpartnerhukuk.com.tr/apartmanda-surekli-su-kacagi-sorunundan-yonetim-sorumlu-mudur-2026-guncel-rehber/) |
| T3 | **Pumps run in the expensive electricity hours.** Time bands of the multi-rate tariff: day 06–17, peak 17–22, night 22–06. At April 2022 residential prices, the peak price is ~2.33 times the night price (my calculation). The same article says night consumption is now also priced at the higher tier. | [Türkiye Gazetesi, 21.04.2022](https://www.turkiyegazetesi.com.tr/ekonomi/tek-zamanli-tarife-ile-faturanizi-dusurebilirsiniz-850959). The prices are old; I could not verify the current EPDK table. |
| T4 | **Urban flash floods and sewer overflows.** On 4 July 2026 there was a downpour in Istanbul. Manholes overflowed and a sewer pipe burst in Kağıthane. The Zincirlikuyu underpass filled with water, and the Üsküdar Sahaflar Bazaar was under about 1 m of water. | [Gazete Oksijen, 04.07.2026](https://gazeteoksijen.com/turkiye/istanbulda-saganak-etkili-oluyor-caddeler-su-icinde-kaldi-trafik-durdu-281275) |
| T5 | **Rotating cuts because of drought.** In İzmir there were rotating cuts between 23:00 and 05:00 from 6 August 2025 to 6 February 2026, affecting 13 districts. The active level of the Tahtalı Dam fell to 0.13% on 30 December 2025. | [İZSU, 06.02.2026](https://izsu.gov.tr/haberler/tahtali-yukselise-gecti-gece-kesintileri-sona-erdi), [BirGün, 06.08.2025](https://www.birgun.net/haber/izmirde-su-krizi-11-ilcede-uygulanacak-donusumlu-su-kesintisi-ne-zaman-basliyor-643774) |
| T6 | **Falling groundwater and sinkholes in Konya.** In some areas the level dropped 7–10 m in a year, in places more than 20 m. There are 604 recorded sinkholes deeper than 1 m. | [Habertürk, 19.08.2024 (Prof. Dr. Fetullah Arık)](https://www.haberturk.com/uzmani-uyardi-iste-obrugun-belirtileri-3712664) |
| T7 | **After an earthquake the network goes blind.** In Hatay the municipality announced that the acute drinking water problem was still growing and advised people not to drink tap water until the analyses were finished. The Minister of Health also said tap water should not be used for drinking. | [Yetkin Report, 04.03.2023](https://yetkinreport.com/2023/03/04/hatayda-icme-suyu-problemi-buyuyor/), [Cumhuriyet, 22.02.2023](https://www.cumhuriyet.com.tr/turkiye/bakan-kocadan-deprem-bolgesi-icin-sebeke-suyu-uyarisi-asla-icme-suyu-olarak-kullanmayin-2054270) |

---

## 2. Ideas

### V1. The booster pump as a leak sensor (direction a)
- **Problem:** T2 and T1. Hidden leaks in apartment buildings go unnoticed until the bill arrives. Even then, the source of the leak is disputed.
- **Idea:** Estimate the flow of a night leak (L/h) from the pump's own behaviour, without adding a sensor.
  - **With pressure-switch (fixed-speed) pumps**, the signals are: number of starts at night, stop intervals, run time and motor current.
  - **In units with a frequency converter (VFD)**, the pump runs continuously at low speed, so there is no on-off cycle. Instead, look at the minimum power and frequency level at night.
- **Why it is original:**
  - Something similar exists: the home booster pump [Grundfos SCALA](https://grundfos.com/uk/learn/research-and-insights/operational-risks-in-a-pressure-boosting-system) has an "anti-cycling" feature. It stops the pump when it detects a small leak or a tap left open.
  - Difference 1: SCALA detects a leak in a single home and switches the pump off. Our idea **estimates the leak flow numerically in a building with many apartments**, separates night use from the leak and gives the manager a report that can serve as evidence.
  - Difference 2: I found no independent academic study that estimates the leak quantitatively from the pump cycle. The sources I found were texts by manufacturers and plumbers.
  - **Originality: 4.**
- **Data:** Synthetic physics simulation (Python, ~150 lines).
  - **Pressure vessel:** Modelled with Boyle's law.
  - **Pump:** Pump curve H(Q), with a pressure switch or PI control for a VFD.
  - **Demand:** N apartments, with Poisson-distributed tap events by time of day.
  - **Leak:** A small constant flow. The labels are known, so accuracy can be measured.
  - **Current:** Computed from hydraulic power / efficiency.
  - The parameters are my assumptions, not from a real building.
- **AI method:**
  - Feature extraction for each night (02–05 window): cycle statistics, minimum power.
  - Regression of the leak flow with gradient boosting.
  - Since there are no labels in the field, changepoint detection against each building's own history.
- **Link to Wilo: Direct.** [Wilo-SiBoost Smart Helix VE](https://wilo.com/gb/en/Products/en/application/wilo-siboost-smart-helix-ve?page=2) is designed for residential buildings. Each pump has a frequency converter, and there is a 4–20 mA pressure sensor on the discharge side. Generic pump for small single-pump units.
- **Metric:**
  - Smallest detectable leak (L/h) at a fixed false alarm rate (e.g. at most 1 a month).
  - MAE of the leak flow estimate (L/h).
  - Number of nights from the start of the leak to detection.
- **Demo: 4.** The physics is simple and suits an electrical-electronics background. Showing "leak slider → the night signature changes" in Streamlit would be impressive.
- **Risks:**
  - The claim "no extra hardware" holds only if the control unit's data is accessible. I did not verify whether SiBoost exposes data. If not, a simple sensor such as a current clamp is needed.
  - Legitimate night use (flushes, elderly residents) can be mistaken for a leak.

### V2. Using the water tank as a battery (direction b)
- **Problem:** T3. Tanks are filled regardless of the tariff, and pumps also run in peak hours.
- **Idea:** Combine a demand forecast with pump scheduling for the multi-rate tariff: fill the tank at night and keep the pump off as much as possible at peak.
- **Why it is original:**
  - At network scale **there are commercial products**. For example, [SUEZ Aquadvanced](https://suez.com/en/uk/water-network-management/real-time-management-and-optimisation/real-time-energy-management) says it can handle any tariff, including spot prices.
  - The search also returned many academic LP/MILP studies (I did not open the full texts).
  - The only angle that could be original is the **apartment scale** (roof tank and booster pump). I did not search for similar work at this scale; unknown.
  - **Originality: 2** (network scale) / **3?** (building scale).
- **Data:**
  - #10 (İBB daily consumption) for the daily demand level.
  - The hourly profile will be synthetic, because `datasets.md` has no hourly demand data.
  - #2 WNTR or a simple mass balance for the tank and pump model.
- **AI method:** Demand forecast with gradient boosting, then a pump schedule with MILP (PuLP or scipy). A safety margin is kept for forecast uncertainty.
- **Link to Wilo: Direct.** The frequency-converter pumps in SiBoost Smart Helix VE, and [Wilo-Actun ZETOS](https://wilo.com/us/en_us/Products/en/products-expertise/wilo-actun-zetos) (its page mentions municipal network and boosting use).
- **Metric:**
  - Daily energy cost (TL). Comparison: the rule "pump when the tank level falls".
  - Violations of the minimum tank level must be 0.
  - Water pumped in peak hours (m³).
- **Demo: 4.**
- **Risks:**
  - The tariff prices are from 2022.
  - The night price advantage for homes may no longer exist (T3).
  - The İBB series **end in 2024**.
  - The hourly profile is synthetic.

### V3. Emptying the lift station well in advance using rainfall forecasts (direction c)
- **Problem:** T4. Wet well pumps react to the level. When a downpour starts the well is already full, causing overflows and flooded manholes.
- **Idea:** A rainfall forecast triggers a separate "pre-emptying" decision for each well. The normal dry-weather flow is also forecast, so that the well is not left empty unnecessarily.
- **Why it is original:**
  - **Something similar exists.** [Icke et al., 2017 (DWES)](https://dwes.copernicus.org/articles/10/69/2017/) applied predictive control with rainfall and dry-weather flow forecasts at the Bennekom wastewater treatment plant in the Netherlands and showed that about 50% of the volume bypassing pre-treatment could be avoided.
  - Difference: that study controls the plant inlet centrally. Our idea works **per station**, with the pump's own data and publicly available rainfall forecasts, in the Turkish context.
  - **Originality: 3.**
- **Data:** Wet well, catchment and pump model with #8 SWMM/pyswmm. #10 (İBB dam rainfall) for a realistic rainfall series.
- **AI method:**
  - Forecast of the flow into the well from rainfall (gradient boosting).
  - Simple model predictive control (MPC) or rule-based pre-emptying.
  - Closed-loop test with pyswmm.
- **Link to Wilo: Direct.**
  - [Wilo-Rexa SOLID](https://wilo.com/ng/en/Catalogue/en/products-expertise/wilo-rexa-solid) runs with speed control through an external Wilo-EFC.
  - [Wilo-Rexa SUPRA](https://wilo.com/gb/en/Products/en/products-expertise/wilo-rexa-supra?t=0) supports ModBus/TCP and OPC UA via DDI.
- **Metric:** Overflow volume (m³), peak pump power (kW) and number of pump starts. Comparison: conventional level control.
- **Demo: 3.** The SWMM wet well model must be built from scratch.
- **Risks:**
  - #10 **ends in 2024**.
  - The model is synthetic.
  - If the forecast is wrong, the well is emptied for nothing and extra energy is spent. The metric must show this separately.

### V4. The well pump as an aquifer sensor (new direction)
- **Problem:** T6. The groundwater level is falling fast, but the level is not measured in most of the thousands of irrigation wells.
- **Idea:** Estimate the **dynamic water level** from the well pump's current, voltage and (if available) frequency.
  - As the level falls, the head rises, the pump's operating point shifts and its power and flow change.
  - No extra sensor is needed. Data collected from all wells gives a regional "aquifer map".
- **Why it is original:**
  - The search returned a US patent that derives well level from motor current ("Non-invasive well level monitoring", US 12066313) and an IoT well monitoring study. I could not open and verify either.
  - I found no study at the scale of Konya that uses a fleet of pumps as a shared sensor network.
  - **Originality: 4** (falls to 3 if the patent is confirmed).
- **Data:** Synthetic grey-box model. Components:
  - **Pump:** Pump curve H(Q) and affinity laws for speed changes.
  - **Motor:** Motor efficiency.
  - **Well level:** Yearly downward trend, seasonality and drawdown during pumping.
  - The parameters are assumptions. The real drops in T6 can be used as the scenario range.
- **AI method:**
  - Physics-informed regression: the pump curve parameters are learned.
  - Kalman filter for the level trend.
  - Purely data-driven gradient boosting for comparison.
- **Link to Wilo: Direct.** [Wilo-Actun ZETOS](https://wilo.com/us/en_us/Products/en/products-expertise/wilo-actun-zetos) is a raw water intake and well pump, and its page mentions agriculture and irrigation. The product page mentions no monitoring option, so this idea directly **fills a gap**.
- **Metric:** MAE of the dynamic level estimate (m), error in the yearly trend (m/year) and robustness against confounders such as pump wear.
- **Demo: 4.** The physics is simple and suits an electrical-electronics background. A map with time series would make a strong presentation.
- **Risks:**
  - Sand, wear and filter clogging also change the current. Separating the effect of the level may require calibration with periodic manual measurements.
  - It will not be validated with real data.

### V5. Quickly finding and prioritising damaged areas after an earthquake (new direction)
- **Problem:** T7. After an earthquake it is not known which parts of the network are damaged. As supply continues, water is lost and the contamination risk grows.
- **Idea:** Rank damaged areas within minutes from a small number of pressure sensors and the flow and power data of pump stations. Then decide which valves to close and which pumps to run.
- **Why it is original:**
  - [WNTR has an earthquake module](https://usepa.github.io/WNTR/disaster_models.html): PGA, PGV, repair rate, fragility curves.
  - There are studies on post-disaster repair sequencing with deep learning, e.g. [Alemzadeh et al., 2020](https://arxiv.org/abs/2007.05880). That study is about interdependent infrastructure, not water networks specifically.
  - The search also showed repair sequencing studies for water networks with GNN or DRL, which I could not open.
  - **Originality: 3.**
- **Data:** #2 WNTR earthquake scenarios (Monte Carlo) on #3 L-TOWN or WNTR's example network. Labels come from the simulation.
- **AI method:** Classification of the damaged area from sensor patterns (gradient boosting or GNN). Greedy search for valve isolation.
- **Link to Wilo: Indirect** (generic pump). Pump station data is used as an additional sensor.
- **Metric:** Share of cases where the damaged area is in the top 3 predictions (top-3 accuracy) and share of the population served in the first 72 hours (in simulation).
- **Demo: 3.**
- **Risks:**
  - The WNTR earthquake module requires node coordinates in metres. I did not verify the coordinate unit of the L-TOWN model.
  - The scope is large.

### V6. A fair plan for rotating cuts in a drought (new direction)
- **Problem:** T5. The cut schedule is made by hand. High areas and customers at the end of the network get less water. When a cut ends, all areas try to refill at the same time and the pumps hit a peak.
- **Idea:** Optimise which area is cut on which night. Goals: equality in the volume supplied, and a lower pump peak during refill by opening areas one after another.
- **Why it is original:**
  - **Something similar exists.** [Kurian et al., 2023 (Water Supply)](https://rbcdsai.iitm.ac.in/publications/equitable-supply-in-intermittently-operated-rural-water-networks) optimises equality with MINLP and shows that the schedule can also be derived from measurements.
  - Difference: ours also accounts for the pump peak during refill after a cut, at metropolitan scale.
  - **Originality: 2.**
- **Data:** #2 WNTR with pressure-dependent demand simulation on #3 L-TOWN.
- **AI method:** Genetic algorithm or Bayesian optimisation with a surrogate model.
- **Link to Wilo: Indirect** (generic pump).
- **Metric:** Gini coefficient of the volume supplied to the areas, water saved (m³) and peak pump power during refill (kW).
- **Demo: 3.**
- **Risks:**
  - EPANET and WNTR are designed for continuous supply. Modelling intermittent supply may need extra work.

### Direction dropped
- **Predicting clogs in wastewater pumps (wet wipes):** [Wilo-Rexa SOLID](https://wilo.com/ng/en/Catalogue/en/products-expertise/wilo-rexa-solid) already has a clog detection algorithm, so originality is low.

---

## 3. Comparison

| Idea | Originality | Link to Wilo | Demo | Data | Turkish context |
|---|---|---|---|---|---|
| **V1** Booster pump = leak sensor | **4** | Direct (SiBoost Smart Helix VE) | **4** | Synthetic physics | T1, T2 |
| **V4** Well pump = aquifer sensor | **4** (3?) | Direct (Actun ZETOS) | **4** | Synthetic physics | T6 (Konya) |
| **V3** Pre-emptying from rainfall forecasts | 3 | Direct (Rexa SOLID / SUPRA) | 3 | pyswmm + İBB rainfall | T4 (Istanbul) |
| V5 Damaged areas after an earthquake | 3 | Indirect | 3 | WNTR earthquake | T7 (Hatay) |
| V2 Tank = battery | 2 / 3? | Direct (SiBoost, Actun ZETOS) | 4 | İBB consumption + synthetic | T3 |
| V6 Fair cut plan | 2 | Indirect | 3 | WNTR | T5 (İzmir) |

**Suggested top 3** (by originality, then link to Wilo, then demo score):
1. **V1, Booster pump = leak sensor.**
2. **V4, Well pump = aquifer sensor.**
3. **V3, Pre-emptying from rainfall forecasts.** Its scores are close to V2, but V2 has commercial counterparts at network scale and fell behind on originality.

**Note:** V1 and V4 share the same thesis: *"The pump is already a sensor."* The two could be combined in one presentation as "Wilo pumps = a sensor network in the field". That fits Wilo's "Connecting" pillar directly.
