# Datasets and Simulation Tools

Verification date: 2026-11-17. The page of every source was opened and checked. Files from the Turkish sources were downloaded and their columns inspected.
Fields marked "unknown" are not given on the source page.

## Summary

Order: sources without a login first, then those that need an account.

| # | Source | Stage | Type | Licence | Size | Login |
|---|---|---|---|---|---|---|
| 1 | EPANET 2.2 | Distribution/Pressure boosting | Simulator | Public domain (EPA) | 3.5 MB | No |
| 2 | WNTR | Distribution/Pressure boosting | Simulator (Python) | Revised BSD | unknown | No |
| 3 | BattLeDIM | Distribution (leaks) | Data, SCADA | CC BY 4.0 | 550.5 MB | No |
| 4 | LeakDB | Distribution (leaks) | Data, simulation | CC BY 4.0 | 13.9 GB | No |
| 5 | SKAB | Pump (cross-cutting) | Data, test rig | GPL-3.0 | repo 34 MB | No |
| 6 | UCI Hydraulic Systems | Pump (cross-cutting) | Data, test rig | CC BY 4.0 | 73.1 MB | No |
| 7 | UCI Water Treatment Plant | Wastewater Treatment | Data, real plant | CC BY 4.0 | 38.5 KB | No |
| 8 | SWMM + pyswmm | Wastewater Transport, Flooding | Simulator | Public domain / BSD2 | unknown | No |
| 9 | İBB Dam Levels | Water Supply | Data, daily | İBB Open Data Licence | 851 KB + 121 KB | No |
| 10 | İBB Dam Rainfall + Daily Consumption | Water Supply, Flooding | Data, daily | İBB Open Data Licence | 313 KB | No |
| 11 | İBB Clean Water Supplied to Istanbul | Distribution | Data, monthly | İBB Open Data Licence | 14 KB | No |
| 12 | İBB Water Consumption by District | Distribution | Data, yearly | İBB Open Data Licence | 13 KB (2015–22) | No |
| 13 | İBB Yearly Water Consumption | Distribution | Data, yearly | İBB Open Data Licence | 9 KB | No |
| 14 | İBB Wastewater Discharged from the Network | Wastewater Treatment | Data, yearly | İBB Open Data Licence | 11 KB | No |
| 15 | İBB Water Used for Green Areas | Irrigation/Reuse | Data, yearly | İBB Open Data Licence | 9 KB | No |
| 16 | İzmir (İZSU) Dam Levels | Water Supply | Data, snapshot + API | İzmir Municipality Open Data Licence | 1 KB | No |
| 17 | İzmir (İZSU) Daily Water Production | Water Supply | Data, snapshot + API | İzmir Municipality Open Data Licence | 0.4 KB | No |
| 18 | Kaggle pump_sensor_data | Pump (cross-cutting) | Data, real pump | Unknown | 124 MB | **Kaggle account** |
| 19 | Kaggle Water Potability | Drinking Water Treatment | Data | CC0 | 525 KB | **Kaggle account** |

Note: for the Turkish sources (#9–17), the size is the byte size of the downloaded file. İBB = Istanbul Metropolitan Municipality; İSKİ and İZSU are the water utilities of Istanbul and İzmir.

---

## Simulation tools

### 1. EPANET 2.2
- **Link:** https://www.epa.gov/water-research/epanet · https://github.com/USEPA/EPANET2.2
- **Licence:** "public domain software" on the EPA page. The GitHub repository states the MIT licence (LICENSE.txt).
- **Size:** Installer (EXE) 3.5 MB, ZIP 2.84 MB ([EPA](https://www.epa.gov/water-research/epanet)).
- **Content:** Extended-period simulation of hydraulics and water quality in drinking water networks. Pipes, nodes, **pumps**, valves, tanks and reservoirs can be modelled. Also used to save energy by optimising pump and tank operation ([GitHub](https://github.com/USEPA/EPANET2.2)).
- **Stage:** Distribution/Pressure boosting.
- **Download:** https://github.com/USEPA/EPANET2.2/releases/download/2.2.0/epanet2.2.zip (Windows GUI only).

### 2. WNTR (Water Network Tool for Resilience)
- **Link:** https://github.com/USEPA/WNTR
- **Licence:** Revised BSD.
- **Size:** Unknown (pip package).
- **Content:** An EPANET-compatible Python package.
  - Simulation types: demand-driven and pressure-dependent hydraulics, water quality.
  - Scenarios: disruptive events such as pipe leaks, and repair strategies.
  - A pump failure scenario is not explicitly mentioned on the page.
- **Stage:** Distribution/Pressure boosting. Used to generate synthetic labelled data (EPANET `.inp` file + leak scenario → pressure and flow time series).
- **Download:** `pip install wntr`

### 8. SWMM 5.2.4 + pyswmm
- **Link:** https://www.epa.gov/water-research/storm-water-management-model-swmm · https://github.com/USEPA/Stormwater-Management-Model · https://github.com/pyswmm/pyswmm
- **Licence:** SWMM public domain ([GitHub](https://github.com/USEPA/Stormwater-Management-Model)). pyswmm BSD2 ([GitHub](https://github.com/pyswmm/pyswmm)).
- **Size:** Unknown.
- **Content:** Simulation of hydrology, hydraulics and water quality for stormwater, wastewater and combined sewer systems ([EPA](https://www.epa.gov/water-research/storm-water-management-model-swmm)).
  - **Pumps** can be modelled and operated with control rules.
  - Surcharge and surface ponding are simulated.
  - Used in flood control and combined sewer overflow (CSO) reduction scenarios.
  - pyswmm allows control logic to be written in Python during the simulation.
- **Stage:** Wastewater Transport (lift station pumps), Flood Prevention.
- **Download:** `pip install pyswmm` (the SWMM engine is included; engine versions 5.1.14–5.2.4 can be selected).

---

## Labelled benchmark datasets

### 3. BattLeDIM (Battle of the Leakage Detection and Isolation Methods)
- **Link:** https://zenodo.org/records/4017659 (DOI 10.5281/zenodo.4017659)
- **Licence:** CC BY 4.0.
- **Size:** 550.5 MB in total.
  - SCADA CSV files per year: Pressures 22.6 MB, Flows 4 MB, Levels 2.7 MB, Demands 56.5 MB.
  - `L-TOWN_Real.inp` 177.2 MB.
- **Content:** SCADA data of the L-TOWN network for 2018 and 2019: pressure, flow, tank level and demand.
  - **Labels:** leak flows in `2018_Leakages.csv` and `2019_Leakages.csv`, plus a report of leaks repaired in 2018.
  - The EPANET model (`L-TOWN.inp`) is included.
  - The number of sensors and the sampling interval are not on the Zenodo page. They may be in README.txt; unknown.
- **Stage:** Distribution. Leak detection and localisation.
- **Download:** Directly from Zenodo, no login. About 190 MB if only the CSVs are downloaded.

### 4. LeakDB
- **Link:** https://zenodo.org/records/13985057 (DOI 10.5281/zenodo.13985057) · code: https://github.com/KIOS-Research/LeakDB
- **Licence:** Data CC BY 4.0 ([Zenodo](https://zenodo.org/records/13985057)), code EUPL-1.2 ([GitHub](https://github.com/KIOS-Research/LeakDB)).
- **Size:** `LeakDB.zip` 13.9 GB.
- **Content:** Artificial but realistic leak scenarios on different networks (e.g. Hanoi). It also has a MATLAB tool for scoring algorithms. The number of scenarios, sensor types and time resolution are not on the pages; unknown.
- **Stage:** Distribution (leaks).
- **Download:** Directly from Zenodo. Because of its size it is **not recommended** for a 3-day demo. Generating our own scenarios with BattLeDIM or WNTR is more practical.

### 5. SKAB (Skoltech Anomaly Benchmark)
- **Link:** https://github.com/waico/SKAB (Kaggle mirror: kaggle.com/yuriykatser/skoltech-anomaly-benchmark-skab)
- **Licence:** GPL-3.0.
- **Size:** The whole GitHub repository is 34,084 KB ([GitHub API](https://api.github.com/repos/waico/SKAB)).
- **Content:** A water circulation rig with an electric motor and a **water pump**.
  - **Sensors:** 2 accelerometer RMS (vibration), motor current, pump outlet pressure, motor body temperature, fluid temperature, voltage, flow (L/min).
  - **Labels:** `anomaly` (0/1) and `changepoint` (0/1).
  - **Number of files:** 34 or 35 CSVs in v0.9, each with a single anomaly (the page gives two different numbers).
  - The sampling rate is not on the page.
- **Stage:** Pump condition monitoring. Cuts across all stages and is **the source with the most direct link to Wilo pumps**.
- **Download:** `git clone https://github.com/waico/SKAB` (data in the `data/` folder). Note: if we embedded the data in our code and distributed it, the GPL-3.0 licence could affect the code too. The data must be kept separate.

### 6. UCI Condition Monitoring of Hydraulic Systems
- **Link:** https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems (DOI 10.24432/C5CW21)
- **Licence:** CC BY 4.0.
- **Size:** ZIP 73.1 MB.
- **Content:** 2,205 load cycles of 60 seconds on a hydraulic test rig.
  - **Sensors:** 6 pressure (100 Hz), motor power (100 Hz), 2 flow (10 Hz), 4 temperature (1 Hz), vibration (1 Hz) and 3 virtual sensors.
  - **Labels** (per cycle): cooler condition, valve condition, **internal pump leakage** (0, 1, 2), accumulator pressure, stability flag.
- **Stage:** Pump condition monitoring. Note: the rig runs on hydraulic oil; it is not a water pump.
- **Download:** `pip install ucimlrepo` → `fetch_ucirepo(id=447)`, or the ZIP from the page.

### 7. UCI Water Treatment Plant
- **Link:** https://archive.ics.uci.edu/dataset/106/water+treatment+plant (DOI 10.24432/C5FS4C)
- **Licence:** CC BY 4.0.
- **Size:** ZIP 38.5 KB.
- **Content:** 527 days of measurements from an urban wastewater treatment plant, 38 continuous variables.
  - Variables are measured at the inlet, primary settling, secondary settling and outlet: flow, pH, BOD, COD, suspended solids, conductivity, etc.
  - Removal efficiencies are included.
  - No ready labels; prepared for classifying plant states by clustering.
  - The data was published in 1993.
- **Stage:** Wastewater Treatment.
- **Download:** `fetch_ucirepo(id=106)`.

---

## Turkish sources

Licence notes:
- **İBB Open Data Licence** ([text](https://data.ibb.gov.tr/license)): Commercial and non-commercial use allowed, **attribution required**. Using the data in a way that implies official endorsement is forbidden.
- **İzmir Municipality Open Data Licence** ([text](https://acikveri.bizizmir.com/tr/license)): Free to use, including commercially, **attribution required**.

### 9. İBB / İSKİ Dam Levels
- **Link:** https://data.ibb.gov.tr/dataset/istanbul-barajlari-gunluk-doluluk-oranlari · https://data.ibb.gov.tr/dataset/istanbul-dam-occupany-rates-data
- **Size:** XLSX 871,515 B · CSV 124,111 B.
- **Content:**
  - **XLSX:** Daily fill level of 10 dams (Ömerli, Darlık, Elmalı, Terkos, Alibey, Büyükçekmece, Sazlıdere, Kazandere, Pabuçdere, Istrancalar) as a ratio from 0 to 1. From 2000-10-23 to 2024-02-19, 8,520 rows.
  - **CSV:** Overall fill level (%) and reserve water. From 2005-01-01 to 2021-04-07, 5,941 rows. The unit of the reserve water column is not in the file.
- **Stage:** Water Supply.
- **Download:** Direct link, no login. CKAN API: `https://data.ibb.gov.tr/api/3/action/package_search?q=baraj`

### 10. İBB / İSKİ Rainfall at Dams and Daily Consumption
- **Link:** https://data.ibb.gov.tr/dataset/istanbul-barajlarina-dusen-gunluk-toplam-yagis-miktari
- **Size:** XLSX 320,750 B.
- **Content:**
  - Coverage: 2011-01-01 to 2024-02-18, 4,797 rows.
  - Columns: daily rainfall at 10 dams and **Istanbul's daily consumption (m³/day)**.
  - The unit of rainfall is not stated in the file.
- **Stage:** Water Supply (demand forecasting), Flooding (rainfall).
- **Download:** Direct link.

### 11. İBB / İSKİ Clean Water Supplied to Istanbul
- **Link:** https://data.ibb.gov.tr/dataset/istanbul-a-verilen-temiz-su-miktarlari
- **Size:** XLSX 13,903 B.
- **Content:** Monthly volume supplied, 2009–2024 (2024: January only).
  - The unit in the metadata is "(m³·1000)/month".
  - **Warning:** values for 2009–2019 are ~10⁴–10⁵, values after 2020 are ~10⁷. The unit looks inconsistent. The December 2019 value (51,278) is markedly lower than other months.
- **Stage:** Distribution.

### 12. İBB / İSKİ Water Consumption by District
- **Link:** https://data.ibb.gov.tr/dataset/ilce-bazinda-su-tuketim-miktari
- **Size:** The 2015–2022 file is 13,006 B. There are also 2000–2015 and 2023 files; their size is unknown.
- **Content:** Yearly consumption (m³) of 39 districts.
- **Stage:** Distribution.

### 13. İBB / İSKİ Yearly Water Consumption
- **Link:** https://data.ibb.gov.tr/dataset/istanbul-yillik-su-tuketimi-verileri
- **Size:** XLSX 9,270 B.
- **Content:** Total yearly consumption (m³) from 1991 to 2023, 33 rows.
- **Stage:** Distribution.

### 14. İBB / TÜİK Wastewater Discharged from the Network by Receiving Environment
- **Link:** https://data.ibb.gov.tr/dataset/alici-ortamlara-gore-sebekeden-desarj-edilen-atiksu-miktari-bin-m3-yil
- **Size:** XLSX 11,558 B.
- **Content:** Yearly volume (thousand m³/year) by receiving environment (river, sea, lake, land, etc.) and by whether the wastewater was treated. 2001–2022, irregular years, 14 rows.
- **Stage:** Wastewater Treatment. Suitable for context and slides, not for training a model.

### 15. İBB Water Used for Green Areas
- **Link:** https://data.ibb.gov.tr/dataset/yillara-gore-park-ve-bahce-gibi-yesil-alanlar-icin-harcanan-su-miktari
- **Size:** XLSX 9,615 B.
- **Content:** Yearly irrigation water (m³) from 2017 to 2025, 9 rows.
- **Stage:** Irrigation/Reuse. Suitable only for context and slides.

### 16. İzmir / İZSU Dam Levels
- **Link:** https://acikveri.bizizmir.com/dataset/barajlarin-doluluk-oranlari
- **Size:** CSV 942 B.
- **Content:** **A snapshot, not a historical series.** The downloaded file had 5 dams and was dated 2026-10-14.
  - Columns: fill level, water height, usable/maximum/minimum capacity, latitude/longitude.
  - There is an API (`https://acikveriwapi.izmir.bel.tr/AcikVeriIzsuApi/DamWaterStatus`). Whether it returns historical data is unknown.
- **Stage:** Water Supply.
- **Download:** https://openfiles.izmir.bel.tr/309436/docs/izsu-baraj-doluluk-oranlari.csv

### 17. İzmir / İZSU Daily Water Production
- **Link:** https://acikveri.bizizmir.com/dataset/gunluk-su-uretimi
- **Size:** CSV 405 B.
- **Content:** **A snapshot.** Type, name and production volume for 10 dams and wells. The file has no date column and does not state the unit.
- **Stage:** Water Supply.
- **Download:** https://openfiles.izmir.bel.tr/309436/docs/izsu-gunluk-su-uretimi.csv

---

## Sources that need an account

### 18. Kaggle pump_sensor_data
- **Link:** https://www.kaggle.com/datasets/nphantawee/pump-sensor-data
- **Licence:** "Unknown" on Kaggle. This risk should be noted before using it in the competition.
- **Size:** 124,058,460 B (~124 MB).
- **Content:** Raw values from 52 sensors on a water pump serving a remote area. The pump failed 7 times in the last year, and the goal is to predict the next failure. Last updated 2019-03-04. Column names and label values are not in the API response and were not verified.
- **Stage:** Predictive maintenance of pumps.
- **Download:** **Kaggle account required.** From the web interface or with `kaggle datasets download nphantawee/pump-sensor-data` (needs an API token).

### 19. Kaggle Water Potability
- **Link:** https://www.kaggle.com/datasets/adityakadiwal/water-potability
- **Licence:** CC0 Public Domain.
- **Size:** 525,187 B.
- **Content:** 9 quality parameters (pH, hardness, TDS, chloramines, sulfate, conductivity, organic carbon, THM, turbidity) for 3,276 water bodies and a `Potability` (0/1) label.
  - **Warning:** The description does not say where or how the data was collected.
  - According to the description, missing values were added to some columns afterwards.
  - Its reliability is low; usable only for a prototype.
- **Stage:** Drinking Water Treatment.
- **Download:** **Kaggle account required.**

---

## Could not be verified

| Source | Status |
|---|---|
| **DSİ streamflow gauging (AGİ) data** | No downloadable open data page was found. The search returned only a [DSİ metadata document](https://cdniys.tarimorman.gov.tr/api/File/GetGaleriFile/425/DosyaGaleri/8848/dsi_metaveri_11.12.2025.doc) and an [article](https://dergipark.org.tr/en/download/article-file/806118) mentioning USBS. |
| **Ankara ASKİ dam levels** | No machine-readable dataset was found. All search results were news sites. |
| **SWaT / WADI (iTrust, SUTD)** | The [data page](https://www.sutd.edu.sg/itrust/itrust-labs/datasets/) says it is shared free of charge but requires a **request form** (up to 3 working days). The content (sensors, actuators, attack labels) is not on the page and could not be verified. |
| **Other metropolitan cities** (open data portals of Ankara, Bursa, Antalya, Konya, etc.) | Not searched. If needed, they can be checked with the same CKAN API method. |
