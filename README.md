<p align="center"><img src="site/assets/nabiz-water.png" alt="NABIZ logo: a water drop on an orbit, Water AI Hackathon 2026" width="520"></p>

<p align="center">
  <a href="https://sayko89.github.io/willo/"><img src="docs/img/banner.svg" alt="NABIZ — The booster pump in the basement already takes the building's water pulse" width="100%"></a>
</p>

<p align="center">
  <a href="https://sayko89.github.io/willo/"><img alt="Live demo" src="https://img.shields.io/badge/live%20demo-open-2EC4C6?style=for-the-badge"></a>
  <a href="submission/NABIZ_Project_Idea.pdf"><img alt="Slides PDF" src="https://img.shields.io/badge/slides-PDF-E4572E?style=for-the-badge"></a>
</p>

<p align="center">
  <img alt="Water AI Hackathon 2026" src="https://img.shields.io/badge/Water%20AI%20Hackathon-2026-0F7C83">
  <img alt="Track: Buildings" src="https://img.shields.io/badge/track-Buildings-2EC4C6">
  <img alt="Status: project idea + simulation" src="https://img.shields.io/badge/status-project%20idea%20%2B%20simulation-E4572E">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-0B2E33">
  <a href="https://github.com/sayko89/willo/actions/workflows/pages.yml"><img alt="Pages" src="https://github.com/sayko89/willo/actions/workflows/pages.yml/badge.svg"></a>
</p>

**Track:** Buildings · **Event:** Water AI Hackathon 2026 (Wilo Türkiye x imece)

**NABIZ** (Turkish for "pulse") is an AI system that makes the tank + booster pump setup in an apartment basement smart. It adds no extra meter. It combines the data the pump already produces (start and stop times, pressure) with a tank level sensor and does two jobs:

- **Fresh tank:** It learns how full to keep the tank based on outage risk. Water does not sit longer than needed, and the building does not run dry during a cut.
- **Night leak:** It finds the flow (L/h), cost (TL/month) and type (pipe or toilet cistern) of leaking water.

NABIZ is designed not as a separate device but as an add-on module for Wilo's remote monitoring platform, [Wilo-Monitor](https://wilo.com/gb/en/Digital-Energy/Digital-Solutions/). The tank decision starts in **suggestion mode**: NABIZ suggests a level and the manager approves it.

> This repository is a **project idea and simulation** study. All numeric results come from simulation, not from measurements in a real building. Assumptions are marked [V]. Details: [`results/summary.md`](results/summary.md).

<p align="center"><a href="https://sayko89.github.io/willo/video/"><img src="docs/img/video-preview.gif" alt="Preview of the NABIZ introduction video; click to watch the full video" width="90%"></a></p>
<p align="center"><a href="https://sayko89.github.io/willo/video/"><b>▶ Watch the full video (3 min)</b></a></p>

---

## Why?

| | |
|---|---|
| **Water cuts made tanks a necessity** | 13 districts of İzmir had night-time cuts from August 2025 to February 2026 ([İZSU](https://izsu.gov.tr/haberler/tahtali-yukselise-gecti-gece-kesintileri-sona-erdi)). Ankara supplies water on a restricted basis ([AA](https://www.haberturk.com/baskentte-kontrollu-su-donemi-3842844)). |
| **Water standing in a tank degrades** | In 200 homes in Diyarbakır, the share of coliform-positive samples was 35% at the tank inlet and 52% at the outlet ([thesis abstract](https://acikbilim.yok.gov.tr/handle/20.500.12812/292765)). In Adana, residual chlorine was measurable in only 4 of 53 apartment buildings ([DergiPark](https://dergipark.org.tr/en/pub/cukurovaummfd/article/420689)). |
| **Night leaks go unseen** | In the US, 10% of homes leak more than 340 L a day ([EPA WaterSense](https://www3.epa.gov/watersense/pubs/fixleak.html)). A 5 L/h leak is ≈3.6 m³ a month, or ≈241 TL at the November 2026 İSKİ (Istanbul) tariff (66.91 TL/m³, excl. VAT). Home pumps (Grundfos SCALA2, DAB Esybox) give only a yes/no leak alarm; the method behind the leak detection Wilo SiBoost offers via SCADA is unpublished ([product page](https://wilo.com/il/en/Products/en/products/siboost2-0-smart-helix-ve_id495)). |

## At a glance

| | |
|---|---|
| User | Property management company, building manager |
| Segment | First complexes with Wilo SiBoost (data ready), then buildings with pressure-switch booster pumps (retrofit sensor) |
| Position | Wilo-Monitor module. Phase 1 in the cloud (start counter), Phase 2 next to the control unit (leak type) |
| Data | Pump control unit, Modbus TCP (Wilo SC2.0: pressure 0.1 bar, running bit, start counter) |
| Extra hardware | Tank level sensor + normally open motorised valve |
| Leak detection (sim.) | ≥20 L/h: 100% · 10 L/h: 85–90% · false alarms 5% · flow error 10% |
| Sparse data (sim.) | Start counter every 1 min: 88% detection at 5–50 L/h, 5% flow error |
| Load on the pump (sim.) | A 10 L/h leak with a 24 L vessel ≈ 48 extra starts/day |
| Leak type (sim.) | Pipe / cistern separation 97% (63% with small cistern pulses) |
| Tank (sim.) | Time in tank vs. float valve 39 → 25 hours; dry hours vs. fixed schedule 38 → 6 |
| Business model (assumption) | Module in the monthly WiloCare package, paid by the property management company; retrofit kit for simple pumps through dealers |

## Try it

- **Live prototype: [sayko89.github.io/willo](https://sayko89.github.io/willo/)**. The leak simulation runs in the browser; sliders change the leak rate, type, night use and vessel size. Source: [`site/index.html`](site/index.html).
- **Interim submission (24 November 2026):**
  - [`submission/NABIZ_Project_Idea_Canvas.pdf`](submission/NABIZ_Project_Idea_Canvas.pdf): one-page canvas with short answers to the 8 questions
  - [`submission/NABIZ_Project_Idea.pdf`](submission/NABIZ_Project_Idea.pdf) ([pptx](submission/NABIZ_Project_Idea.pptx)): 10-page presentation with sources for all 8 questions
  - [`submission/email.md`](submission/email.md): submission email
- **Introduction video:** [watch it here](https://sayko89.github.io/willo/video/), 2 min 58 s, silent with captions. File: [`site/video/NABIZ_Video.mp4`](site/video/NABIZ_Video.mp4). Source and script: [`source/video-v2/`](source/video-v2/).
- **Canvas text and sources:** [`docs/canvas-draft.md`](docs/canvas-draft.md)
- **Extra experiments (large tank, out-of-model test):** [`results/strengthen.md`](results/strengthen.md)
- **Jury questions and answers:** [`docs/jury-questions.md`](docs/jury-questions.md) · **Quick user survey:** [`docs/quick-validation.md`](docs/quick-validation.md)

<p align="center"><a href="https://sayko89.github.io/willo/#leak-demo"><img src="docs/img/prototype.png" alt="Live prototype: building cross-section, booster pump and the stop times NABIZ sees" width="90%"></a></p>

---

## How does it work?

### 1. Leak: the pump is already a sensor

While the pump is stopped, the building is fed from the pressure vessel. A leak drains that vessel, so the pump's stop time is **T_off ≈ ΔV / Q_leak**.

- Wilo's calculated flow register comes in 100 L/h steps. Leaks of 2–50 L/h stay below one step, so that register reads 0 all night. Stop time, on the other hand, is measured with one-second resolution.
- Night use (flush, tap) only **shortens** a stop. The longest stops over 7 nights therefore form a narrow cluster around ΔV / Q and give the leak away.
- **Type:** The flow of a pipe leak depends on pressure (Q ∝ √p), while a cistern leak is pulsed and independent of pressure. A logistic regression combines these two physical signatures.

<p align="center"><img src="results/leak_night_trace.png" alt="Pressure and pump state on a night without a leak and a night with a 5 L/h leak" width="90%"></p>
<p align="center"><img src="results/leak_estimate_vs_true.png" alt="Estimated vs. true leak rate" width="55%"></p>

### 2. Fresh tank: when the schedule changes, the fixed rule breaks down

We built a 180-day scenario [V]. The cuts become more frequent as in İzmir (every 3rd day, then every 2nd day, then every day) and shift to daytime as in Ankara, and there are also unannounced cuts. Four policies are compared: float valve, fixed rule, a fixed schedule set at installation, and NABIZ.

<p align="center"><img src="results/tank_tradeoff.png" alt="Trade-off between freshness and outage security" width="70%"></p>
<p align="center"><img src="results/tank_week_trace.png" alt="One week after cuts became daily, 08-22" width="90%"></p>

**An honest reading:**
- NABIZ keeps water 35% fresher than the float valve, but accepts about 6 dry hours in 166 days.
- Compared with a fixed schedule set at installation, it gives 6 times fewer dry hours at the same freshness.
- Compared with the best-tuned fixed rule the difference is small. That tuning, however, is only known in hindsight.

---

## What is different

| | Grundfos SCALA2 | DAB Esybox | Phyn Plus | Keraflo Tanktronic | Wilo SiBoost (SCADA) | **NABIZ** |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Leak yes / no | ✓ | ✓ | ✓ | – | ✓ | ✓ |
| Leak rate and TL/month | – | – | hole size | – | ? | ✓ |
| Leak type | – | – | – | – | ? | ✓ (sim.) |
| Unit for multi-apartment buildings | – | – | – | ✓ | ✓ | ✓ |
| Suggests tank level from outage risk | – | – | – | manual schedule | – | ✓ learns |
| Tank water age | – | – | – | – | – | ✓ |

? = no published information, a question for Wilo.

## Assumptions and limits

- There is no real building data. Building, vessel, usage and outage parameters are assumptions [V].
- Control with a frequency converter (SCe) is also modelled; the real threshold of the zero-flow test is unknown. Extra robustness tests (SCe, vessel air loss, noise, busy nights, sparse data, pump starts, check valve): [`results/summary.md` §3](results/summary.md).
- Wilo-Monitor's data interval, SiBoost's leak detection method and the permitted number of pump starts are unknown; they are listed as questions for Wilo ([`docs/canvas-draft.md`](docs/canvas-draft.md) §8).
- Telling leak types apart depends on how the cistern refills. We do not know this yet; it will be tested on the rig ([`docs/v1-test-rig.md`](docs/v1-test-rig.md)).
- The user need has not yet been confirmed by interviews ([`docs/interview-guide.md`](docs/interview-guide.md)).

---

## Running it (Windows PowerShell)

Tested with Python 3.13.

```powershell
git clone https://github.com/sayko89/willo.git
cd willo
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

python scripts\run_leak.py    # night leak: 260 test runs, a few minutes
python scripts\run_tank.py    # tank policies: 20 scenarios x 180 days, ~30 s
python scripts\run_checks.py  # extra robustness tests, ~6 min
python scripts\build_site.py  # copies the result JSONs to site/data/

cd site
python -m http.server 8000    # web page: http://localhost:8000
```

If `Activate.ps1` fails with "running scripts is disabled" (needed only once):

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

When a change to `site/` reaches the `main` branch, `.github/workflows/pages.yml` publishes the page to GitHub Pages. To publish manually: Actions → "Deploy site to GitHub Pages" → Run workflow.

## Repository layout

```
src/sim/leak_sim.py        Building booster pump + pressure vessel + leak, Modbus-like 1 Hz output
src/sim/leak_estimator.py  Leak rate and type from stop times
src/sim/tank_sim.py        Tank level policies, water age, outage scenario
scripts/                   Scripts that run the experiments
results/                   Charts, metrics, summary.md
site/                      Web page and introduction video (GitHub Pages)
submission/                24 November interim submission: canvas, slides (PDF/PPTX), email text
source/canvas.py           Builds the canvas PDF
source/video-v2/           Introduction video: animation (anim.html), renderer (render.py), script (script.txt)
source/video/              First video version: script (script.py), simulation clips (sims.py), editing (build.py)
docs/                      Validation notes, simulation and rig design, canvas
app/, src/data.py, src/model.py   First demo skeleton (Streamlit), kept as a backup
```

### First demo skeleton (Streamlit)

```powershell
streamlit run app\main.py     # http://localhost:8501
python src\data.py            # regenerates data/sample/synthetic_pump.csv
```

`data/sample/synthetic_pump.csv`: 14 days of **synthetic** pump data at 15-minute intervals. Not a real measurement.

### User survey (quick validation)

A 3-minute survey (in Turkish) for building managers, caretakers and plumbers: **https://form.jotform.com/263266805000045**

It tests the assumption that building managers make tank and leak decisions without data today and would find a weekly water report useful (canvas Questions 2 and 8). How it was sent out: [`docs/quick-validation.md`](docs/quick-validation.md). **Results (9 answers):** [`docs/survey-results.md`](docs/survey-results.md). 8 people found the weekly report useful; 4 had already experienced a leak or a float valve failure.

### Web page: desktop and phone versions

Live page: https://sayko89.github.io/willo/ (`site/index.html`, GitHub Pages)

The page uses **tabs** rather than one long scroll: clicking a tab at the top opens only that section, and each section ends with Previous/Next links. Sections can be linked directly, for example `…/willo/#leak-demo` for the live prototype and `#tank-demo` for the tank simulation.

There are two versions depending on screen width. They share one file, and the layout switches at 760 px:

| | Desktop (>760 px) | Phone (≤760 px) |
|---|---|---|
| Menu | All tabs side by side in the top bar | Current section name and a **☰ Sections** button in the top bar; tapping it opens the tab list |
| Comparison table (What is different) | 6-column table | A separate card per product, with the NABIZ card first and highlighted |
| Assumption and decision tables | Table with columns | Each row becomes a labelled card (Assumption / Status / How it will be tested) |
| Live prototype and charts | Simulation and panel side by side | Stacked; charts are redrawn to fit the screen width |

### Rebuilding the submission files

```bash
python source/canvas.py submission/NABIZ_Project_Idea_Canvas.pdf
python source/video/sims.py leak 23.04 sim_leak.mp4   # night leak animation (uses src/sim)
python source/video/sims.py tank 21.81 sim_tank.mp4   # fresh tank animation (results/tank_week_trace.json)
```

For the current video, serve `source/video-v2/` on port 8777 with the Inter fonts in `fonts/`, then run `render.py`. The older `build.py` expects 1920×1080 images of the slides (`s01.png` … `s10.png`) and `end.png` in the working folder. Requirements: reportlab, playwright, ffmpeg (with libass), Inter typeface.
