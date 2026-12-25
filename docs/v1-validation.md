# V1 Validation: Booster Pump = Leak Sensor

Date: 2026-11-17.
- Manuals of Wilo and competing products were downloaded as PDFs from the official sites and read one by one.
- Sources that could not be read or opened are marked "could not be verified".

## Summary

| Question | Result |
|---|---|
| a) Does SiBoost expose data? | **Yes, Modbus TCP is standard.** Readable from the control unit: pressure, pump running bit, start counters and operating hours. **Current cannot be read.** With a communication module per pump (CIF), **electrical power (W) and speed (rpm)** can be read. |
| a-extra) Can power or frequency be used instead of current? | **Yes.** Helix2.0-VE has no current data, but it has `powerInput` (W) and `speed` (rpm). For V1, power is a more direct signal than current. |
| b) What do competitors do? | Grundfos SCALA2 and DAB Esybox give a **yes/no leak alarm** and stop the pump. Phyn Plus estimates the size of the leak **with an extra device**. **Wilo's own page mentions "leakage detection"**, but the method is unclear (see risk). |
| c) Was the 46% confirmed? | **The TÜİK bulletin itself could not be reached.** Official alternative: according to the Ministry of Agriculture and Forestry, the average water loss rate is **33.54%**. |

---

## a) Data exposed by SiBoost Smart Helix VE

### Which control unit?
- The current model is **Wilo-SiBoost2.0 Smart Helix VE** with the **Smart Controller SCe2.0** control unit ([product page](https://wilo.com/il/en/Products/en/products/siboost2-0-smart-helix-ve_id495)).
- How the SCe variant works is explained in the installation and operating manual of **Wilo-Control SC2.0-Booster** ([PDF, Ed.01/2023-09](https://cms.media.wilo.com/dcidocpfinder/wilo629451/7984526/wilo629451.pdf)). Section 5.2 describes SC and SCe separately. The "Control device type" list in Modbus register 40003 also has an "SCe" option.
- The older "SiBoost Smart Helix VE" page linked earlier in `idea-pool` mentions an "SCe" control unit. I **could not verify** the Modbus table of the older generation.

### Control unit level (SC2.0 / SCe2.0)
Source: SC2.0-Booster manual.
- **Communication:** According to the manual, the control unit is prepared for connection via ModBus TCP *"as standard"* (p.17).
  - Extra communication modules exist for Modbus RTU, BACnet MS/TP and BACnet IP (p.18).
  - There are also SBM (collective run) and SSM (collective fault) dry contact outputs.
- **Readable data** (Modbus parameter table, p.55–59):

| Register | Data | Unit/resolution | Meaning for V1 |
|---|---|---|---|
| 40026 | Actual value (system pressure) | 0.1 bar | Rate of pressure fall. The resolution is coarse and must be tested in simulation. |
| 40033–40036 | Pump status 1–4, bit 3 = Running | Bit | If this bit is polled often, **start and stop times** can be derived. |
| 40077–40078 | Number of switching-on procedures of the system | Counter | Number of starts at night (difference between two readings). |
| 40081–40088 | Total switching cycles of pump 1–4 | Counter | Number of starts per pump. |
| 40097–40104 | Total operating hours of pump 1–4 | 1 h | **Too coarse** for night analysis. |
| 40139–40140 | Fault status | Bitmap | To separate conditions such as faults and dry running from the leak signal. |

- **This table has no register for current, power or frequency.** The "Pump data set" menu on the control unit's display shows some diagnostic data of the pumps (p.44), but nothing says it can be read over Modbus.

### Pump level (Helix2.0-VE with a CIF module)
Source: [Wilo Modbus data point list](https://cms.media.wilo.com/cdndoc/wilo194406/11516106/wilo194406.html). The [Wilo Modbus page](https://wilo.com/gb/en/Digital-Energy/Building-automation/Data-points-and-data-point-list/Modbus/) lists **SiBoost2.0 Smart 1** and **Helix2.0-VE** as compatible with the CIF Modbus RTU (2190368) and CIF Ethernet Multiprotocol (2211408) modules.

| Input register | Data | Unit | Helix2.0-VE support |
|---|---|---|---|
| 1 | pressure | cm H₂O (×10) | ✅ |
| 2 | flow (**calculated**) | 0.1 m³/h | ✅ Note: the list says this value must not be used for closed-loop control. |
| 3 | energyConsumption | 1 kWh | ✅ Too coarse for night analysis. |
| 4 | **powerInput** | **1 W** | ✅ |
| 6 | electricalCurrent | 0.1 A | ❌ Only on Stratos, ChronoLine IL-E, Stratos GIGA ≤7.5 kW and VeroLine IP-E. |
| 7 | **speed** | **rpm** | ✅ |

**Answer to question a-extra:** **Electrical power (W)** can be used instead of current.
- Power reflects the hydraulic load more directly than current: P_el = ρ·g·Q·H / η.
- Frequency (Hz) is not given directly; **speed (rpm)** is given instead. I assume speed is proportional to frequency (neglecting motor slip). I did not verify the motor type of Helix2.0-VE.
- Calculated flow is also available, but Wilo does not guarantee how accurate it is at low flow. A night leak is exactly in that low-flow region, so we do not rely on it.

**Older Helix VE (IF-Modbus module):** According to the [IF-Modbus data point list](https://cms.media.wilo.com/cdndoc/wilo181065/3657434/wilo181065.html), `power input` (W) and `speed` (rpm) are supported in the "MVIE, …" family. `Electrical Current` is listed for "MVIE, … (0.55…7.5 kW)". At the top of the list "MVIE/MVISE/MHIE/HELIX VE" appear on the same line, but it is not certain that Helix VE is included in this row.

### Cloud and remote monitoring
- The product page mentions an optional Wilo-Gateway for remote monitoring ([product page](https://wilo.com/il/en/Products/en/products/siboost2-0-smart-helix-ve_id495)).
- I **could not verify** how the Wilo-Smart Gateway connects to SiBoost (Wilo Net or Modbus) and which data it sends to the cloud. I did not open and read the Gateway manual ([PDF](https://cms.media.wilo.com/dcidocpfinder/wilo456456/5643043/wilo456456.pdf)).

### A finding that affects the V1 simulation: the SCe zero-flow test
The manual (p.14) describes the zero-flow test as follows: when a single pump runs in the lower frequency range at constant pressure, the test is repeated at intervals. It briefly raises the setpoint; if the pressure does not drop again, there is zero flow and the pump is switched off.

This means:
- An SCe system with a frequency converter also goes into an on-off cycle at night.
- Without a leak, the zero-flow test succeeds, the pump stops and pressure falls slowly.
- With a leak, pressure falls faster, so **stop intervals get shorter and the number of starts goes up**.
- In both fixed-speed (SC) and frequency-converter (SCe) systems, **start/stop times** could therefore be the main signal that reflects a leak. Whether this is true will be tested in simulation.

### Conclusion (a)
- **The claim "no extra hardware" is partly true.**
  - Modbus TCP is standard, so start/stop times and pressure can be read **without extra hardware**. All that is needed is a small client that polls Modbus often.
  - Reading power and speed needs **a CIF module per pump**. It is Wilo's own accessory, but still counts as added hardware.
- **What this means for the demo:** The model should be designed with two input levels.
  - **Level 1:** Control unit data only (starts/stops + pressure).
  - **Level 2:** Level 1 plus pump power.
  - The demo shows how much Level 2 adds to accuracy.

---

## b) Leak features of competing and similar products

| Product | What it does | Output | Extra hardware | Source |
|---|---|---|---|---|
| **Grundfos SCALA2** (home booster) | The "anti cycling" feature is **off** by default. When off, the pump gives an alarm if it starts 40 times in a fixed pattern but keeps running. When on, starts/stops in a fixed pattern are treated as a leak in the system: it **stops the pump** and gives "alarm 3". | Yes/no alarm | None | [SCALA2 installation and operating manual, 10.3.4](https://api.grundfos.com/literature/Grundfosliterature-5769057.pdf) |
| **DAB Esybox Pop** (home booster) | According to the manual, the electronic control can detect a leak from its frequency. In Basic mode it stops the pump and waits for a manual reset. In Smart mode it changes the restart pressure difference (RP) to reduce the effect of the leak. Default mode: Smart. | Yes/no alarm, pump status | None | [Esybox Pop manual, 7.2.3.10 and 7.3.1](https://www.dabpumps.com/sites/default/files/document/esybox_pop_dab_instruction_manual_web_version_multi_60231842.pdf) |
| **Phyn Plus** (smart shut-off valve) | Installed on the main line. During a "Plumbing Check" it closes the water, measures the pressure drop (dP, psi) and calculates an **estimated leak diameter** (dD, inch). Alarm thresholds depend on dP and dD. The article mentions no leak flow or cost output. | dP, dD, alarm | **Yes** (valve and sensor) | [Phyn help center](https://helpcenter.phyn.com/help/what-are-the-plumbing-check-thresholds-to-get-a-plumbing-check-alert) |
| **Wilo-SiBoost2.0 Smart Helix VE** | The product page says the optional SCADA interface also enables *"monitoring and leakage detection"*. The method, the output and who does it (Wilo or the SCADA side) are unclear. **Could not be verified.** | Unknown | SCADA connection | [Product page](https://wilo.com/il/en/Products/en/products/siboost2-0-smart-helix-ve_id495) |

### How V1 differs, point by point

| Feature | SCALA2 | Esybox | Phyn Plus | **V1** |
|---|---|---|---|---|
| Leak yes/no | ✅ | ✅ | ✅ | ✅ |
| **Leak rate (L/h)** | ❌ | ❌ | ❌ (gives diameter, not flow) | ✅ Goal |
| **Cost (TL/month)** | ❌ | ❌ | ❌ | ✅ (flow × water tariff; the tariff is entered by the user) |
| **Leak type** (leaking cistern / pipe) | ❌ | ❌ | ❌ | ✅ Goal (hypothesis: a cistern leak leaves a periodic refill pattern, a pipe leak a constant base flow) |
| Monitoring without stopping the pump | Depends on the setting | Yes, in Smart mode | Shuts off water during the test | ✅ Passive monitoring |
| Multi-apartment building and booster unit | ❌ (home unit) | ❌ (home unit) | ❌ (single line) | ✅ |
| Extra hardware | None | None | Yes | None (Level 1) / CIF module (Level 2) |
| Trend over time and report to the manager | ❌ | ❌ | In the app | ✅ |

### Risk to originality
- Detecting a leak from the start/stop pattern is **not a new idea**: both Grundfos and DAB do it in their products.
- Wilo also says "leakage detection" on its own product page.
- V1 is original in three points:
  1. It estimates the leak's flow and cost numerically.
  2. It tells leak types apart.
  3. It works passively in a building unit with several pumps.
- **Suggestion:** The presentation should emphasise **"the leak's flow, cost and type"**, not "leak detection".
- **Suggestion:** Ask a mentor at the bootcamp what Wilo's "leakage detection" on the SCADA side is.

---

## c) The 46% non-revenue water rate

- **TÜİK bulletin:** `data.tuik.gov.tr` redirects to `veriportali.tuik.gov.tr`. This portal returns 403 or an empty page to automated access. **I could not open and verify the bulletin.**
- The [alomaliye.com page](https://www.alomaliye.com/2025/12/09/su-ve-atiksu-istatistikleri-2024/) that relays the bulletin **does not mention** a loss or non-revenue water rate.
- At the moment the 46% figure appears only in the [İstiklal column](https://www.istiklal.com.tr/yazarlar/kentsel-su-sisteminde-kayip-ve-kacaklari-1063570h).
- **Official alternative:** the [General Directorate of Water Management of the Ministry of Agriculture and Forestry, 04.12.2022](https://tarimorman.gov.tr/SYGM/Haber/1076/Bugun-Dunya-Su-Kayiplari-Gunu) gives the current average water loss rate in Türkiye as 33.54%. The same page gives a 2040 target of 10%.
- **Legal target:** for metropolitan and provincial municipalities, at most 30% by 2023 and at most 25% by 2028 ([Circular 2021/47](https://www.tarimorman.gov.tr/Duyuru/1461/Icme-Suyu-Sistemlerinde-Su-Kayiplarinin-Azaltilmasina-Yonelik-Is-Termin-Plani-Genelgesi-Yururluge-Girmistir)).
- **Difference between the terms:**
  - 33.54% is the **water loss** rate.
  - 46% is the **non-revenue water** rate. It also includes uses that are authorised but not billed (e.g. fire service, park irrigation). The two cannot be compared directly.
  - An article in Ekonomi Gazetesi, based on data from the General Directorate of Water Management, gives for 2021 a physical loss of 24.09%, an administrative loss of 9.45% and non-revenue water of 38.67% ([26.03.2026](https://www.ekonomigazetesi.com/surdurulebilir-ekonomi/su-karnesinin-en-buyuk-kirigi-su-kaybi-75544)). This is a secondary source.
- **Suggestion for the presentation:** Use **33.54%** (Ministry) as the official figure and the **2028 target of 25%**. To use 46%, the TÜİK bulletin must be opened in a browser and the relevant table verified.
- Note: V1 targets leaks inside the building, **after the municipal meter**. These leaks reach the customer's bill and do not count in the network loss statistics. The national loss rate should be used in the presentation only as general context.
