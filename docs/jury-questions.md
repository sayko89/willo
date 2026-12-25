# Jury questions and our answers

Hard questions that may come up in the interim review and in the final on 5 December. Each answer is short and says where the evidence is.

### 1. "The 10% error is in your own simulation. How do you know it will be the same in reality?"
We do not know, and we do not claim it. What we did:
- We tested the estimator on a building and usage model we had not used when designing it: old cistern, different pressure setpoints, twice the noise. Result: 97% of leaks ≥10 L/h were found, and the flow error was again 10% (`results/strengthen.md` §B).
- The method rests on physics (T_off = ΔV / Q). ΔV is measured at installation with a test valve, so the model is calibrated to the building.
- The real measurement comes in the final: 12 V rig, needle valve, scale (`docs/v1-test-rig.md`). We are asking Wilo for a real SiBoost record for a pilot.

### 2. "Large complexes have large vessels and a lot of night use. Does it work there?"
Partly, and we measured it. The detection limit grows with vessel size: 5 L/h with a 24 L vessel, 20 L/h with 100 L (`results/strengthen.md` §A). Therefore:
- The report states the building's limit openly: "smallest leak we can see: X L/h".
- In a large complex, 20 L/h equals one cistern running continuously in a single apartment: ≈14 m³ and ≈960 TL a month.
- The most sensitive results are in apartment buildings with simple pumps. The retrofit kit is for that segment.

### 3. "Is this AI, or just a threshold rule?"
Physics tells us which quantity to measure. AI does the following:
- **Separating night use from the leak:** The simple "pumped volume / time" method counts usage as a leak and has 131% error; ours has 10%.
- **Classifying the leak type:** Logistic regression decides pipe or cistern (97%).
- **Learning the building's outage pattern and suggesting a tank level:** When the schedule changed, a fixed schedule left 6 times more dry hours at the same freshness.

Every building is different, so a rule cannot be tuned by hand for each one; the model calibrates itself in each building.

### 4. "Do building managers really need this, and would they pay?"
We asked 9 people in a pilot survey: managers, a property company, technical staff, a plumber and residents (`docs/survey-results.md`).
- 8 found the weekly report useful. The only person who said no lives in a building with neither a tank nor a booster pump.
- 4 had already experienced a leak or a float valve failure: a pipe leak in the basement, a leak at the pump connection, an overflow.
- On paying, 3 people said "yes" and 4 "depends on the price". We have not asked about a price yet, so willingness to pay is still an assumption.

This is a preliminary check. The sample is small and consists of people we know, and we entered the answers into the form ourselves. Before the final we will clarify the price question in face-to-face interviews. Payment channel: the monthly WiloCare package, paid by the property management company.

### 5. "Why two ideas? Which is the main one?"
The main product is the night leak. The tank suggestion is a second benefit from the same data (pump + tank level). The only extra hardware is a level sensor and a motorised valve. One user (building management), one place (the basement), one screen (the weekly report).

### 6. "Wilo SiBoost already offers leak detection. What is different about yours?"
The method behind SiBoost's SCADA leak detection, and what it reports, are unpublished; we listed this as a question for Wilo. Our proposal is to give flow (L/h), cost (TL/month) and type. We do this as a Wilo-Monitor module, from the start counter the control unit already carries. It is a layer on top of Wilo's existing product, not a competitor.
