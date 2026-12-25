# Fresh Tank Validation

Date: 2026-11-19.
- Every claim has a source link next to it. PDFs were downloaded and their text was read.
- Sources that could not be opened are marked **"could not be verified"**, and those seen only in a search engine summary **"partly verified"**.
- Sentences starting with "Comment:" are my own inference, not a source.
- Quotes from Turkish sources are translated.

## Summary

| Question | Result |
|---|---|
| a) Is there evidence for the problem? | **Strong.** 3 field studies in Türkiye (Diyarbakır, Adana ×2) and a study of 178 buildings in Taiwan show that water standing in a tank degrades. The Taiwan study describes the dilemma exactly: tanks are oversized for fear of cuts, and chlorine falls quickly. The cuts in İzmir and Ankara in 2025-26 were confirmed with official sources. |
| a) Is there a regulation on cleaning residential tanks? | **I found none.** The only binding provision is in the Legionella regulation (cold water tanks are cleaned at least twice a year). It covers only places such as hospitals, hotels and shopping centres, **not homes**. |
| b) Is there a similar product? | **Partly.** Keraflo Tanktronic (UK) sets the tank level electronically and by schedule. It does no demand forecasting, outage risk or water age calculation. The Wilo break tank comes only with a float switch and a level indicator. I found no similar feature at Grundfos. |
| c) Is it technically feasible? | **Yes, but extra hardware is needed:** a level sensor and a motorised valve. Demand can be derived from the level sensor and booster pump data together. The physics of water age is simple (approximately τ ≈ V/Q), but how the tank mixes is uncertain. |
| d) What does AI add? | **Moderate.** Demand forecasting, learning the building's outage pattern by itself and optimising the level are better than a fixed timer. But a simple rule may capture a large part of the benefit. This is a risk with the jury. |

---

## a) Evidence for the problem

### Quality of tank water

| Study | Place, sample | Finding | Status |
|---|---|---|---|
| Çalık O. (advisor Ali Ceylan), medical specialty thesis ([YÖK Açık Bilim](https://acikbilim.yok.gov.tr/handle/20.500.12812/292765), [tezara](https://tezara.org/theses/164560)) | Central Diyarbakır, 200 homes; samples from both the tank inlet and the tank outlet | According to the abstract, coliform bacteria were found in 35% of mains samples at the tank inlet and 52.0% of samples at the outlet. Coliforms at the outlet vary significantly with the tank's volume, whether it is kept locked, its material, its age and how often water enters it. | **Partly verified.** The YÖK site could not be reached because of a DNS error, and tezara returned 403. The findings come from the abstract shown by the search engine. I do not know the year of the thesis. |
| Aydın R., Atakav Y., [Ç.Ü. Müh.-Mim. Fak. Dergisi 33(1), 2018](https://dergipark.org.tr/en/pub/cukurovaummfd/article/420689) | Seyhan, Adana; 53 apartment buildings, 159 samples (tank inlet, tank outlet, 1st floor) | Residual chlorine could be measured in the tanks of only 4 buildings. 5% total coliforms at the tank outlet. | Verified (article page). The inlet rates in the Turkish and English abstracts do not agree. |
| Wang G.S., Chen H.W., [Water Sci. & Tech.: Water Supply 6(2), 2006, doi:10.2166/ws.2006.046](https://scholars.lib.ntu.edu.tw/bitstreams/4124c91a-0ae4-4e85-a99b-c3e495b9155e/download) | 3 cities in Taiwan, 178 buildings, 323 samples | Rooftop tanks are in most cases built much larger than needed to avoid shortages, and residual chlorine falls quickly because of the long retention time. Most microbial regrowth was seen in samples with chlorine below 0.2 mg/L. | Verified (PDF read). |
| [EPA Distribution System Toolbox, Water Age, EPA 815-F-22-002, 2022](https://www.epa.gov/system/files/documents/2022-04/ds-toolbox-fact-sheets_water-age-mgt_final-508_revised.pdf) | Guidance | Excessive water age can increase disinfection by-products, use up residual disinfectant and allow microbial growth. It says water age rises when use is low or the tank is oversized. | Verified (PDF read). |

**Reading the Diyarbakır figures correctly (important for the presentation):**
- 35% is for the **mains water entering** the tank. Some of the water is already contaminated when it arrives.
- The tank raises this to 52%, an increase of 17 points.
- Comment: Fresh Tank can reduce only the part caused by the tank; it cannot solve contamination from the mains. Instead of "the tank spoils the water", it is more accurate to say **"the tank makes incoming water worse, and how often water enters the tank affects this significantly"**.

### Who cleans the tank?
- **Adana survey** ([Aydın, Atakav, Ceylan, Ç.Ü. Müh.-Mim. Fak. Dergisi 31(ÖS 2), 2016](https://dergipark.org.tr/en/download/article-file/307763)). Carried out with 528 people who use a tank.
  - **55.1%** of participants **are caretakers**, and 58.9% are primary school graduates.
  - 42.6% do not know how often the tank should be cleaned.
  - Only **22.5%** of tanks are cleaned **as often as recommended**.
  - This is the best source supporting the claim that "tanks are mostly cleaned by untrained caretakers".
- **The figure "59% untrained" must not be used for apartment buildings.** [Çamur, İlter, Topbaş, Turk J Public Health 16(1), 2018](https://dergipark.org.tr/en/download/article-file/532282) reports that 59.0% of the staff cleaning tanks had no training in it. That figure is about **municipal tanks**.

### Regulation
- **Turkish regulation on the control of Legionnaires' disease** ([Official Gazette 13.05.2015/29354, PDF](https://hsgm.saglik.gov.tr/depo/birimler/mikrobiyoloji-referans-laboratuvarlari-ve-biyolojik-urunler-db/Dokumanlar/LEJYONER_HASTALIGI_KONTROL_USUL_VE_ESASLARI_YONETMELIK.pdf)):
  - Article 8(1)(a): cold water tanks are emptied, cleaned and disinfected at least twice a year, hot water tanks at least three times a year.
  - Article 8(1)(b): no dead zones where water stands or flows very slowly.
  - **Scope (Article 5):** inpatient health facilities, tourist accommodation, nursing homes, large shopping centres and similar. **Homes and apartment buildings are not covered.**
- **Ministry of Health circular on cleaning residential tanks: could not be verified.**
  - The authors of the Adana article say the Ministry of Health warns users to have water tanks cleaned twice a year by professionals, but cite no primary source.
  - [An old news item on memurlar.net](https://www.memurlar.net/haber/679318/bakanliktan-uyari-suya-dikkat.html) mentions a circular aimed at health institutions (date unclear).
  - Comment: I **found no binding interval** for tank cleaning in homes. This is a gap and supports the "nobody is responsible" argument in the presentation.
- **Turkish regulation on water for human consumption:** According to a search summary, quality is assessed in water from the tap ([alomaliye](https://www.alomaliye.com/2005/02/17/insani-tuketim-amacli-sular-hakkinda-yonetmelik/)). I did not open and read the article text; **could not be verified.**
- **International reference:** The UK's health and safety regulator HSE ([page](https://www.hse.gov.uk/Legionnaires/things-to-consider.htm)) recommends:
  - Keeping stored water to a minimum, *"just enough for 1 day's usage"*.
  - Checking at least once a year that the tank is clean.
  - Keeping stored water below 20°C.
  - Comment: The idea of "keeping the tank low" has official backing.

### The 2025-2026 cuts and demand for tanks

| Claim | Source | Status |
|---|---|---|
| From 6 August 2025, 13 districts of İzmir had planned rotating cuts between 23:00 and 05:00, which ended on 6 February 2026. The active level of the Tahtalı Dam was 0.13% on 30 December 2025. | [İZSU, 06.02.2026](https://izsu.gov.tr/haberler/tahtali-yukselise-gecti-gece-kesintileri-sona-erdi) | Verified (official). |
| The first cut programme in İzmir: 6–21 August 2025, 5 zones, 11 districts. | [memurlar.net / İHA, 06.08.2025](https://www.memurlar.net/haber/1142818/izmir-de-bes-bolgede-donusumlu-su-kesintisi-basliyor.html) | Verified. |
| The frequency changed later: from "every 3rd day" to "every 2nd day" (September 2025), then to "every day" (December 2025). | Search summaries ([Yeni Şafak](https://www.yenisafak.com/izmirde-su-kesintileri-2-gunde-1e-dusuruldu-izmirde-hangi-mahallelerde-su-kesintisi-var-iste-su-kesintisi-programi-h-4747100), [Milliyet](https://www.milliyet.com.tr/galeri/izmir-su-kesintisi-17-aralik-2025-izmirde-sular-nerede-kesik-sular-ne-zaman-gelecek-iste-izsu-planli-su-kesintisi-programi-7503723)) | Partly verified. |
| Ankara: because of the drought, ASKİ announced it would supply water in a controlled way in the hours when least is used. The drought has lasted about 18 months. | [Habertürk / AA, 04.12.2025](https://www.haberturk.com/baskentte-kontrollu-su-donemi-3842844) | Verified. |
| Production of home water tanks in İzmir rose by close to 100% in the previous two months. | Statement by a manufacturer, [Haber7 / AA, 31.07.2025](https://www.haber7.com/guncel/haber/3551756-su-kesintileri-izmirlileri-su-deposu-almaya-yoneltti) | Verified, but not an official statistic. |
| Searches for "home water tank" rose by 150%. | [NTV, 09.01.2026](https://www.ntv.com.tr/ntvpara/galeri-su-kesintileri-artiyor-depo-almak-isteyenlerin-aramalari-artti-1706724) | The article does not say where the figure comes from. Weak. |

- Comment: The cut schedule in İzmir changed at least three times in 6 months. It is a concrete example for the "a fixed timer is not enough" argument in section d).
- **I found no official data on rising demand for apartment building tanks.** Most news is about home tanks.

---

## b) Similar solutions

| Product / study | What it does | Difference from Fresh Tank | Status |
|---|---|---|---|
| **Keraflo Tanktronic** (UK) | Electronic tank management. Monitors level and temperature and fills the tank with a motorised valve. Each tank can follow up to 10 schedules with its own operating levels, and a holiday schedule varies capacity with demand. It can send alarms to the building management system (BMS). | The level changes according to a **schedule entered manually by the user**. There is **no** demand forecast, outage risk or water age calculation (not in the brochure). Its market is the UK: continuous supply, no problem with cuts. | Verified ([brochure PDF](https://cdn.shopify.com/s/files/1/0620/6219/8980/files/Tanktronic-6p-Flyer-2022-ID-42803.pdf)). **Closest competitor.** |
| **Wilo break tank** (PE intermediate tank, 150–3000 L) | An intermediate tank that connects the booster pump to the mains indirectly. Supplied with a water level indicator and a float switch for low level. | Passive. No electronic or variable level control, no water age management. | Verified ([product page](https://wilo.com/gb/en/Products/en/accessory/break-tank-for-sanitary-water-application-rectangular-version)). Comment: **an opportunity for Wilo**, since the tank and pump are already in the same system. |
| **Grundfos** | Booster sets have a "hygienic manifold" design that leaves no dead zones ([page](https://www.grundfos.com/ca/learn/research-and-insights/hygienic-designed-manifold)). The Home Booster manual recommends draining and flushing the tank if water is not used for a long time. | I found no tank level or water age management. | Partly (search summary only). |
| **Research at municipal network scale** (Technion, Shmaya and Ostfeld) | Pump and tank operation that balances cost and water age in network tanks; model predictive control (MPC) under uncertain demand. | At the scale of a city network, not a building. Comment: the method has a scientific basis, but I found no application to apartment tanks. | **Could not be verified** (MDPI returned 403; only a [search summary](https://ostfeld.net.technion.ac.il/files/2025/06/202.pdf)). |
| **EPA recommendation** | Optimising pumping and tank filling/draining. It also recommends not oversizing the tank. | Guidance, not a product. | Verified ([PDF](https://www.epa.gov/system/files/documents/2022-04/ds-toolbox-fact-sheets_water-age-mgt_final-508_revised.pdf)). |
| **Products in Türkiye** | Alarko's digital pump panel has a water level indicator ([manual](https://www.alarko-carrier.com.tr/Data/Files/Dokumanlar/kullanim-kilavuzu/dijital-pompa-kontrol-panosu-kk-d1-17-04-2024.pdf)). Ajax and Sonoff sell smart valves that shut off the water on a leak. | None handles water age or a dynamic level. | Partly (search summary only; I did not open the Alarko manual). |

**Conclusion on originality:**
- **Setting the level electronically is not new** (Tanktronic).
- Four things I did not find in my searches:
  1. Automatic level according to outage risk.
  2. Deriving demand from booster pump data.
  3. A cleaning alert based on water age.
  4. A product for apartment buildings under intermittent supply.
- This means "I did not find it", not "it does not exist". It should be put to a mentor.

---

## c) Technical feasibility

### Typical installation (assumption)
Mains → inlet valve with float → basement tank → booster pump → apartments.
- **Assumption:** This layout is common in Turkish apartment buildings.
- Variants are possible: a roof tank (gravity feed), a bypass line around the tank, or direct supply from the mains without a tank.
- Ask in the interviews which layout is common (demographic part of the interview guide).

### What is needed to set the level dynamically

| Component | Task | Note |
|---|---|---|
| Level sensor (hydrostatic pressure transmitter or ultrasonic) | Measures the volume in the tank: V(t) = A·h(t) | I do not know whether the Wilo break tank's own level indicator has an electrical output. |
| Motorised ball valve or solenoid valve (on the inlet line) | Makes the "closing level" variable | Must be normally open: if power or the controller fails, the tank fills up to the float level as it does today. **The existing float valve stays as overflow protection.** |
| Controller (ESP32 or Raspberry Pi) | Reads booster pump data over Modbus, drives the valve, sends data to the cloud | Shared with the hardware of the V1 test rig. |
| Optional: temperature sensor | Monitors HSE's 20°C limit | Cheap. |
| Optional: free chlorine sensor | Validates water age directly against quality | Expensive and needs maintenance. Not in the first version. |

I did not verify prices.

### Estimating demand: how much is possible from booster pump data?
Mass balance: A·dh/dt = Q_in − Q_out. The water leaving the tank (Q_out) equals the water pumped by the booster pump and the building's demand.

| Method | How | Reliability |
|---|---|---|
| **1. Fall in level while the valve is closed** | Q_out = −A·dh/dt | **The most direct.** Fresh Tank controls the valve, so the closed intervals are known. The tank's base area (A) is measured at installation. |
| **2. Booster pump data** | Wilo Helix2.0-VE gives *calculated flow* (0.1 m³/h) with a CIF module. The SC2.0 control unit gives the pump running bit and pressure ([v1-validation.md](v1-validation.md)). | Wilo says calculated flow should not be used for closed-loop control. I do not know its accuracy at low flow; it must be tested. |
| **3. While the valve is open** | Q_in = Q_out + A·dh/dt | If Q_out comes from the booster pump, the inlet flow can be computed. **If the valve is open but Q_in ≈ 0, the mains is cut.** The building thus keeps its own outage log. |

**Honest note:** With a level sensor, booster pump data is **not essential** for finding demand (Method 1 is enough).
- What booster pump data adds: Method 3, cross-checking and synergy with V1 (leak).
- Comment: On its own, Fresh Tank has a weaker link to Wilo; the combined version strengthens it.

### The physics of water age
Definition: the time a parcel of water has spent in the network ([EPANET 2.2 manual](https://usepa.github.io/EPANET2.2/3_network_model.html)). Here it is used as "time since entering the tank". The four tank mixing models in EPANET are on the same page:

| Model | Assumption | Age in the tank | Which tank it fits (EPANET) |
|---|---|---|---|
| **Fully mixed** | All water entering the tank mixes instantly and completely | From the mass balance: **da/dt = 1 − (Q_in / V)·a**. In steady state **a ≈ V/Q**. | Tanks operated in fill-and-draw fashion |
| Two-compartment | Two separate fully mixed compartments | The second compartment represents the dead zone, where age is higher. | Short-circuiting flow and dead zones |
| **Plug flow (FIFO)** | No mixing at all, first in first out | The age of outgoing water is that of the oldest parcel, ≈ V/Q in steady state. | Baffled tanks with simultaneous inflow and outflow |
| Plug flow (LIFO) | Last in first out | **Water at the bottom is never renewed unless the level drops that far.** Its age can grow without limit. | Tall, narrow tanks with inlet and outlet at the bottom |

**The main lever:** Whichever model holds, in steady state age is proportional to stored volume divided by demand (V/Q). **We cannot change demand, but we can change V.**
- Example (not real data, only a ratio): if the tank holds 3 days of demand, the mean age under full mixing is about 3 days. If the level is kept at 1 day of demand, it falls to about 1 day.
- A LIFO-like tank also needs to be **lowered from time to time** (to renew the water at the bottom).
- I do not know which model applies to Turkish apartment tanks. It depends on where the inlet and outlet are and on the shape of the tank.
- The fully mixed model can be used in the presentation. Model uncertainty is marked as an "assumption"; two models are compared in the final.

### Target level
- V_target(t) = max( V_reserve(t), V_min ).
- **Reserve needed:** V_reserve = forecast demand (over the expected cut) + safety margin.
- **Physical floor:** V_min, the minimum level that prevents the booster pump from running dry.
- If the age limit is exceeded (i.e. the tank stays full for long because of the reserve), **a cleaning suggestion or alert to the manager** is sent.
- **The reserve always has priority:** the system must not leave the building without water.

---

## d) "Why isn't a simple timer enough?"

| | Fixed rule or timer (Tanktronic-like) | Fresh Tank (with AI) |
|---|---|---|
| Reserve volume | Fixed level entered by hand | Forecasts the building's own demand (day, hour, season, holiday). The reserve is computed from the expected length of the cut. |
| Cut schedule | Entered by hand and updated by hand when it changes | The cut schedule in İzmir changed at least 3 times in 6 months (see a). The building detects a cut itself with Method 3, learns the pattern and fills the tank in advance. Announced cuts can also be an input (İSKİ has an outage lookup page; I **did not verify** a machine-readable interface). |
| Water age | Not calculated | Calculated continuously from measured demand and the mixing model. |
| Cleaning | By calendar or not at all | Alerts based on the history of water age and temperature. |
| Cost of errors | If the level is set low, water runs out in a cut; if set high, it goes stale | Estimates the uncertainty and balances the two (probabilistic forecast and model predictive control). |

**Honest assessment:**
- Calculating water age is physics, not AI.
- A simple rule such as "keep the level at k times average daily use and fill up before an announced cut" can also capture a large part of the benefit.
- AI's real contribution is in two places:
  1. **Setting the balance between reserve and freshness for each building under uncertain, changing cuts.**
  2. **Producing demand and outage data without an extra meter.**
- If the jury asks "couldn't a rule do this?", answer with these two points and the example of the changing schedule in İzmir.

---

## Score table (1–5)

Comment: The scores are my assessment, not a measurement. They should be updated after the interviews.

| Criterion (weight) | Fresh Tank | V1 Leak | Combined |
|---|---|---|---|
| Problem-need-solution fit (25%) | **4.** Strong evidence at building scale (4 field studies), the dilemma is described in the Taiwan study, and the cuts are current. It is not known whether users really feel this pain. | **3.** Data on in-building leaks in Türkiye is weak: the national loss rate covers the network, not leaks after the meter ([v1-validation](v1-validation.md) c). | **3.** Two problems split the story. The fit depends on which one is the main problem. |
| Originality (20%) | **4.** Electronic level control exists (Tanktronic), but outage awareness, water age and booster pump data were not found together. | **3.** Grundfos, DAB and Wilo already have leak detection. The only difference is flow, cost and leak type. (The 4 points given on 2026-11-17 were lowered after the competitor findings in v1-validation.) | **4.** The frame "the pump is the building's sensor" is more original with two uses. |
| Meaningful use of AI (20%) | **3.** Forecasting and optimisation are meaningful, but a simple rule can capture a large part of the benefit (see d). | **4.** Deriving a leak rate from an indirect signal is a real estimation and learning problem. | **4.** A shared demand model does both jobs. |
| Feasibility (20%) | **3.** Extra hardware is needed (sensor and valve; the components are mature, as Tanktronic proves). I have no open dataset for this setup, so it can only be tested in simulation. A wrong level decision carries a risk: the building may run dry. | **4.** Level 1 data can be read over Modbus without extra hardware; the simulation and test rig are designed. | **3.** The scope is large and two separate validations are needed. |
| Impact and growth (15%) | **3.** The impact is more on health and water quality. I have no evidence of a direct saving in water **quantity** (question 7 of the 8 stays weak). Indicator: tank water age (hours), percentage of time above the age limit. | **4.** Direct water saving (L/h, TL/month). | **4.** Both quantity and quality. |
| **Weighted total** | **3.45** | **3.55** | **3.55** |

- Comment: The difference is 0.1 points, within the uncertainty of the assessment. This table does not decide the choice; **the interviews will.**
- Deciding questions:
  1. Do managers and residents worry more about stale tank water, running dry in a cut, or the water bill and leaks?
  2. How common is the tank + booster pump layout?
  3. Who cleans the tank, and how often?

## Open points
- Open the full text of the Diyarbakır thesis in a browser; verify the year and method.
- Is there a Ministry of Health or municipal rule on cleaning residential tanks? Ask a mentor or the Provincial Health Directorate.
- Can level data be read on Wilo's SiBoost / break tank side? Ask a mentor.
- Effect of Fresh Tank on water **quantity**: can losses such as overflow and water drained for cleaning be measured? I found no source.
