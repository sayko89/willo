# Project Idea Canvas — NABIZ

**Date:** 2026-11-23 · **Track:** Buildings · **Status:** draft for the 24 November interim submission · **Simulation:** `results/summary.md`

> **NABIZ — The booster pump in the basement already takes the building's water pulse.**
> We read this signal with AI to keep the water in the apartment tank fresh and the plumbing leak-free.

**Decision note:** On 2026-11-23 the **combined version** (Fresh Tank + V1 leak) was chosen as the main idea. Reasons:
- The evidence for the Fresh Tank problem is stronger and more current (water cuts).
- V1 brings a direct effect on water quantity and the strongest AI argument.
- Both use the same data and the same model (the building's usage fingerprint). The story therefore stays with one user (building management) and one place (the tank + booster pump in the basement).

**Review from Wilo's point of view (2026-11-23):**
- NABIZ was positioned as a module added to Wilo-Monitor, not a separate device.
- Suggestion mode first for the tank: the decision stays with the manager.
- A business model and a pump-start indicator were added.
- Instead of "quality" we now state what we measure: how long water stays in the tank.

**State of the evidence:** No interviews have been done. The evidence for the problem rests only on published field studies and official sources. Claims about user needs are marked **(assumption)**. Interviews were left until before the final (`docs/interview-guide.md`).

---

## 1. Problem
Drought-related cuts (night cuts in 13 districts of İzmir from August 2025 to February 2026 [1], restricted supply in Ankara [2]) made apartment buildings depend on a basement tank + booster pump. This setup creates two blind spots:
- **The tank dilemma.** In a tank kept full, water goes stale. In 200 homes in Diyarbakır, coliforms were found in 35% of samples at the tank inlet and 52% at the outlet [3]. In Adana, residual chlorine was measurable in the tanks of only 4 of 53 apartment buildings [4]. In 178 buildings in Taiwan, tanks are oversized for fear of cuts and chlorine falls quickly [5]. A tank kept low, however, leaves the building dry during a cut.
- **Night leaks.** In the same plumbing, leaking cisterns and pipes reach the shared bill unnoticed. A 5 L/h leak is 3.6 m³ a month, ≈241 TL/month at the November 2026 İSKİ tariff [6]. According to the US EPA, 10% of homes have leaks that waste more than 90 gallons a day (≈340 L, ≈14 L/h); a worn toilet flapper is one of the common causes [19]. We found no data on how common in-building leaks are in Türkiye; that the rate is similar is an **(assumption)**.

## 2. Target user and need
- **First user:** Property management company and building manager.
- **Segment:** Buildings with a central tank + booster pump, in two steps:
  1. Complexes that have a system with a control unit such as Wilo SiBoost. The data is ready in the control unit [14][20].
  2. Apartment buildings with simple pressure-switch pumps. These have no data and need a retrofit sensor [23][24].
- **Where they struggle (assumption):**
  - Deciding how full to keep the tank when a cut is announced or the schedule changes.
  - Knowing when to have the tank cleaned.
  - Finding out why the shared water bill went up.
- They make all three decisions without data today.

## 3. Current approach and its gap
- **Tank level:** The float valve always fills the tank to the top; there is no level decision at all. Keraflo Tanktronic, which manages level electronically, sets it according to a **manually entered schedule**. It does not consider outage risk or water age [7].
- **Cleaning:** In Adana, 55.1% of the people cleaning tanks are caretakers. Only 22.5% of tanks are cleaned as often as recommended [8]. We found no binding cleaning interval for homes (the Legionella regulation does not cover them) [9].
- **Leak:**
  - Home pumps such as Grundfos SCALA2 and DAB Esybox give only a yes/no leak alarm and stop the pump. They do not give flow, cost or leak type, and are not meant for units serving many apartments [10][11].
  - **Wilo itself:** SiBoost2.0 offers "monitoring and leakage detection" through an optional SCADA interface. Its method and what it reports (flow or alarm) are unpublished [20].
  - Wilo-Monitor offers real-time remote monitoring and predictive maintenance [21]. We found no published information that it gives the flow of in-building leaks or makes tank level decisions.

## 4. Proposed solution
- **Position: a module added to Wilo-Monitor.** We are not selling a separate box.
  - **Phase 1, in the cloud:** The control unit's start counter is enough even at 1-minute intervals. Flow, cost and the tank suggestion are computed from it (simulation, `results/summary.md` §3E).
  - **Phase 2, inside or next to the control unit:** Leak type (pipe or cistern) needs per-second pressure.
- **Tank hardware:** A level sensor in the tank and a normally open motorised valve at its inlet.
- **Tank decision, suggestion mode first:**
  - NABIZ suggests a target level: fill up when outage risk rises, go down to about 1 day of use when risk is low. This agrees with the advice of the UK's HSE [12].
  - The manager approves it, and only then does the valve move.
  - Automatic valve control is enabled after a pilot. Reason: in automatic mode the simulation shows ≈6 dry hours in 166 days. Responsibility for a decision that can leave a building without water should not be handed to software before the model is verified in a real building.
- **What the manager sees:** A weekly **"building water report"** on the phone: age of the water in the tank, outage reserve (hours), night leak (L/h, TL/month, pipe or cistern), cleaning suggestion.
- **Safety:** The existing float valve stays in place. If the device fails, the valve stays open and the system works as it does today.
- **Business model (assumption):**
  - WiloCare packages provide remote data and a monthly status report for a fixed monthly fee [25]. NABIZ is added to that package as a module. The property management company pays; in return it sees leaks and their cost before the bill does.
  - A retrofit kit for apartment buildings with simple pumps, through dealers and plumbers.

## 5. The role of AI
- **Usage fingerprint:** Without a flow meter, it learns the building's hourly consumption from pump start/stop times, pressure and tank level.
- **Decision 1 — tank:**
  - Forecasts hourly demand (90th percentile of the same hour over the last 28 days).
  - Keeps the building's own outage log: if the valve is open but no water enters the tank, the mains is cut. It learns the outage pattern.
  - With these it holds enough water to bridge the next expected cut and no more, plus an adjustable base reserve for unannounced cuts.
- **Decision 2 — leak:**
  - Derives the leak rate from the distribution of night-time pump stop intervals (T_off) (Q ≈ ΔV / T_off).
  - Filters out legitimate night use (flush, tap).
  - **Simulation result (260 test runs):** All leaks ≥20 L/h and 85–90% of 10 L/h leaks were found. On detected leaks the flow error is 10%; false alarms are 5%. A simple method such as "pumped volume / time" has 131% error, because it counts night use as a leak.
  - If data arrives from the cloud every minute, the start counter gives the same result: 88% detection and 5% flow error for 5–50 L/h leaks. The pump "running" bit, read sparsely, misses starts; at 60 s detection falls to 6% (`results/summary.md` §3E).
  - It tells leak types apart from two physical signatures:
    - The flow of a pipe leak depends on pressure (Q ∝ √p), so it drains the vessel faster in the high-pressure first half of the cycle.
    - A cistern leak draws water in pulses.
  - Type accuracy in simulation is **97%**. If the cistern refills in very small pulses (0.3 L) it falls to 63%, so it will be verified on the rig.
- **Why a simple rule is not enough:**
  - İzmir's cut schedule changed at least 3 times in 6 months: every 3rd day, then every 2nd day, then every day [13]. A fixed timer either overfills and lets water go stale or leaves the building dry.
  - Night flushes shorten T_off, so a fixed threshold gives false alarms.
  - Competitors already give yes/no with a threshold; we give flow, cost and type.
  - In simulation, when the schedule changed, a fixed schedule set at installation led to 6 times more dry hours at the same freshness (38 vs. 6 hours).
  - Every building has a different profile, and a rule cannot be tuned by hand for each one.
- **Honest note:** The water age calculation is physics (age ≈ volume / demand). AI's job is the forecast and the decision.

## 6. Data and feasibility
- **Available (confirmed from sources):**
  - The Wilo SC2.0/SCe2.0 control unit provides Modbus TCP as standard: system pressure (0.1 bar), pump running bit, start counters [14].
  - From a Helix2.0-VE pump with a CIF module, power (W), speed (rpm) and calculated flow can also be read [15].
  - Wilo-Monitor monitors existing and third-party systems in real time [21]. Remote monitoring projects with Smart Gateway are being moved to Wilo-Monitor [22].
  - Simple booster pumps: pump + diaphragm tank + pressure switch (e.g. Wilo-Initial Jet System [24]). Wilo-Connect sensor LPWAN monitors up to three pumps that are not networked, including third-party ones, with current transformers and additional sensors, and sends the data to the cloud over LTE-M/NB-IoT [23].
- **Extra hardware needed:**
  - For leaks, no new sensor in complexes with SiBoost; the data is in the control unit. What a Wilo-Monitor connection requires is a question for Wilo. A simple pump needs a pressure and a current sensor.
  - For the tank, a level sensor and a motorised valve. The components are mature; Tanktronic uses the same hardware commercially [7].
- **Tools:**
  - Working simulation: leak (260 test runs) and tank (20 scenarios × 180 days). Code in the repository: `scripts/run_leak.py`, `scripts/run_tank.py`.
  - A prototype page that runs in the browser: `site/index.html`.
  - A 12 V booster pump test rig has been designed. The parts list is ready; pump ≈1,219 TL [16].
- **Not verified (assumption):**
  - The threshold of the SCe zero-flow test (factory setting). In simulation, leaks below the threshold were measured (100% at 10 L/h and above), and those above it were flagged as a large leak because the pump "did not stop at night"; leak type needed a separate model for SCe (99%).
  - Whether the pressure vessel is standard equipment on SiBoost.
  - At what interval Wilo-Monitor carries the start counter, and whether the LPWAN sensor sends the number of starts.
  - The method behind SiBoost's SCADA leak detection.
  - How water mixes in Turkish apartment tanks.
  - Whether leak type separation works with real cisterns (97% in simulation, 63% with small pulses).
  - We do not have access to real building data yet.

## 7. Expected water impact
- **Time in the tank (simulation):** The mean time that tap water spends in the tank falls from 39 to 25 hours compared with a float valve. The price is about 6 dry hours in 166 days; with the float valve it is under 1. The outage scenario and building are assumptions, and the mixing model is fully mixed [17].
  - This is not a water quality measurement. According to the EPA, the risk of disinfectant depletion and microbial growth increases with water age [26]; an effect on quality can only be shown by measurement.
- **Quantity:** Every 5 L/h leak found means 3.6 m³ of water and ≈241 TL a month [6].
- **Indicators:**
  - Tank water age (hours) and share of time above the age limit (%).
  - Dry hours during cuts (target: 0).
  - Smallest leak detected (L/h).
  - Detection delay (number of nights).
  - False alarms (per month).
  - Pump starts / day. As a leak drains the vessel the pump starts on its own: with a 24 L vessel, a 10 L/h leak means ≈48 extra starts a day (simulation, `results/summary.md` §3F). For the effect on pump life, the permitted number of starts must be obtained from Wilo.
- **Growth (assumption):**
  - A multi-building dashboard for property management companies.
  - A software layer for the Wilo break tank + SiBoost package [18].
  - Monitoring aquifer levels from well pumps with the same "pump = sensor" approach.

## 8. First test
- **Assumptions that must hold:**
  1. A small leak can be measured from T_off even with 0.1 bar pressure resolution and night use.
  2. Demand can be estimated accurately enough from pump and level data.
  3. Building managers make these decisions without data today and would pay for this information.
- **Hackathon day:**
  - On the 12 V rig, a 2–50 L/h leak is opened with a needle valve, the true flow is measured by weight and the model's estimate is shown live. Metrics: mean absolute error (MAE) and smallest leak detected.
  - The simulation is done (`results/summary.md`). In the final it is repeated with the outage record of a real building.
- **Extra robustness tests (done, `scripts/run_checks.py`):**
  - When the vessel loses air, the flow error rises to as much as 34%. Recalibrating from pump run time brings it down to 3%.
  - On busy nights (3–5 uses per hour) detection falls to 73% and false alarms rise to 10%.
  - A leaking pump check valve looks like a "pipe leak" and cannot be told apart; the report will name it as the plumber's first check.
  - With data every minute, detection is 88% with the start counter and 6% with the "running" bit.
- **Before the final:**
  - 3 interviews: a building manager, a resident, a plumber or booster pump service. The guide is ready (`docs/interview-guide.md`).
  - A business model conversation with a Wilo dealer: would building management pay a monthly fee, and who installs the retrofit kit?
  - Questions for Wilo:
    - How does SiBoost's SCADA leak detection work, and does it give a flow rate?
    - What is the SCe zero-flow threshold in L/h?
    - At what interval does Wilo-Monitor carry the start counter?
    - What is the permitted number of pump starts?
    - What is the share of SiBoost and simple pumps in Turkish complexes, and how are the tanks laid out?
    - Could a real SiBoost record be shared for a pilot?

---

## Sources
1. İZSU, 06.02.2026 — https://izsu.gov.tr/haberler/tahtali-yukselise-gecti-gece-kesintileri-sona-erdi
2. Habertürk / AA, 04.12.2025 — https://www.haberturk.com/baskentte-kontrollu-su-donemi-3842844
3. Çalık O., medical specialty thesis, Diyarbakır (abstract; the full text could not be opened) — https://acikbilim.yok.gov.tr/handle/20.500.12812/292765
4. Aydın, Atakav, Ç.Ü. Müh.-Mim. Fak. Dergisi 33(1), 2018 — https://dergipark.org.tr/en/pub/cukurovaummfd/article/420689
5. Wang & Chen, Water Sci. & Tech.: Water Supply 6(2), 2006 — doi:10.2166/ws.2006.046
6. İSKİ residential tier 1, November 2026: water 44.63 + wastewater 22.28 = 66.91 TL/m³ (excl. VAT; the tariff is updated monthly) — https://www.endeks24.com/istanbul-da-suya-her-ay-zam-2027-de-de-surecek-tavan-yuzde-2 (19.11.2026). Official January 2026 table: https://iskiapi.iski.gov.tr/uploads/2026_aylik_su_ve_atiksu_birim_fiyatlari_KLAS_Oe_R_d363120d24.pdf · Calculation: 5 L/h × 720 h = 3.6 m³ × 66.91 TL ≈ 241 TL
7. Keraflo Tanktronic brochure — https://cdn.shopify.com/s/files/1/0620/6219/8980/files/Tanktronic-6p-Flyer-2022-ID-42803.pdf
8. Aydın, Atakav, Ceylan, Ç.Ü. Müh.-Mim. Fak. Dergisi 31(ÖS 2), 2016 — https://dergipark.org.tr/en/download/article-file/307763
9. Turkish regulation on the control of Legionnaires' disease, Official Gazette 29354 (Art. 5 scope, Art. 8) — https://hsgm.saglik.gov.tr/depo/birimler/mikrobiyoloji-referans-laboratuvarlari-ve-biyolojik-urunler-db/Dokumanlar/LEJYONER_HASTALIGI_KONTROL_USUL_VE_ESASLARI_YONETMELIK.pdf
10. Grundfos SCALA2 manual, 10.3.4 — https://api.grundfos.com/literature/Grundfosliterature-5769057.pdf
11. DAB Esybox Pop manual, 7.2.3.10 — https://www.dabpumps.com/sites/default/files/document/esybox_pop_dab_instruction_manual_web_version_multi_60231842.pdf
12. HSE, Legionnaires' disease — https://www.hse.gov.uk/Legionnaires/things-to-consider.htm
13. Yeni Şafak and Milliyet news (search summaries, partly verified) — `docs/fresh-tank-validation.md` §a
14. Wilo-Control SC2.0-Booster manual, p.17, p.55–59 — https://cms.media.wilo.com/dcidocpfinder/wilo629451/7984526/wilo629451.pdf
15. Wilo Modbus data point list — https://cms.media.wilo.com/cdndoc/wilo194406/11516106/wilo194406.html
16. `docs/v1-test-rig.md` (SEAFLO SFDP1-012-035-21, idefix, 2026-11-17)
17. EPANET 2.2 tank mixing models — https://usepa.github.io/EPANET2.2/3_network_model.html
18. Wilo break tank — https://wilo.com/gb/en/Products/en/accessory/break-tank-for-sanitary-water-application-rectangular-version
19. US EPA WaterSense, Fix a Leak Week — https://www3.epa.gov/watersense/pubs/fixleak.html (10% / 90 gallons: WaterSense fact sheet)
20. Wilo SiBoost2.0 Smart Helix VE product page — https://wilo.com/il/en/Products/en/products/siboost2-0-smart-helix-ve_id495
21. Wilo Digital Solutions / Wilo-Monitor — https://wilo.com/gb/en/Digital-Energy/Digital-Solutions/
22. Wilo, migration of Smart Connect projects to Wilo-Monitor — https://wilo.com/gb/en/Expansion-of-Wilo-Monitor/
23. Wilo-Connect sensor LPWAN — https://wilo.com/at/de/Katalog/en/accessory/wilo-connect-sensor-lpwan
24. Wilo-Initial Jet System — https://wilo.com/gb/en/Products/en/products-expertise/wilo-initial-jet-system
25. WiloCare service brochure — https://cms.media.wilo.com/cdndoc/wilo443711/4966228/wilo443711.pdf
26. EPA Distribution System Toolbox, Water Age (EPA 815-F-22-002, 2022) — https://www.epa.gov/system/files/documents/2022-04/ds-toolbox-fact-sheets_water-age-mgt_final-508_revised.pdf
