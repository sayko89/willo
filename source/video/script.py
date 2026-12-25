# Narration per scene: (source, [caption lines]); source = png still or "sim:<name>"
SCENES = [
 ("s01.png", [
  "This Water AI Hackathon 2026 project is called NABIZ, Turkish for “pulse”.",
  "The booster pump in the basement already takes the building's water pulse. We read that signal with AI.",
 ]),
 ("s02.png", [
  "Water cuts made apartment buildings depend on basement tanks: İzmir had six months of night cuts, and Ankara restricted its supply.",
  "But water standing in a tank degrades: in Diyarbakır, coliform-positive samples were 35% at the tank inlet and 52% at the outlet.",
  "Night leaks go unseen too. A leak of 5 litres per hour means 3.6 m³ of water and about 241 TL a month.",
 ]),
 ("s03.png", [
  "The building manager makes these decisions, and today decides how full to keep the tank and why the bill went up without any data.",
  "The float valve always fills the tank to the top. Home pumps only say whether there is a leak, not how large it is or where it comes from.",
 ]),
 ("s04.png", [
  "NABIZ is a software module added to Wilo-Monitor. Leaks need no extra meter; the pump's start counter is enough.",
  "For the tank we add a level sensor and a motorised valve. We start in suggestion mode: NABIZ suggests, the manager decides.",
 ]),
 ("s05.png", [
  "Every Monday the manager sees the building's water report on their phone: water age, outage reserve and night leak.",
  "When a leak is found, “cistern type, 289 TL a month” goes straight to the plumber as a work order.",
 ]),
 ("s06.png", [
  "The AI learns the building's usage fingerprint from pump data and makes two decisions.",
  "First, it learns the outage pattern and keeps enough water for the next cut. Second, it measures the leak and classifies its type.",
 ]),
 ("sim:leak", [
  "In simulation, look at the same night in two buildings: no leak at the top, a pipe leak of 10 litres per hour at the bottom.",
  "The leak slowly drains the pressure vessel; the pump starts again and again all night.",
  "NABIZ computes the leak rate from these stop times. Our error in simulation is 10%; the simple “volume divided by time” method gives 131%.",
 ]),
 ("s07.png", [
  "What is original: a leak shows in the pump's stop time, not in its flow rate.",
  "Competitors say whether there is a leak; we give its flow, cost and type.",
 ]),
 ("s08.png", [
  "The data is already in Wilo's devices: the control unit provides pressure and the start counter over Modbus as standard.",
  "What we do not know, we wrote down as questions for Wilo: the data interval, the zero-flow threshold and a real record for a pilot.",
 ]),
 ("sim:tank", [
  "The tank side: from a 180-day outage scenario, the week when cuts moved to every day, 08–22.",
  "The float valve keeps the tank full and water waits up to two days. When the cuts change, the fixed schedule drains the tank to the bottom.",
  "NABIZ learns the outage pattern: it protects the reserve and keeps water fresher than the float valve.",
 ]),
 ("s09.png", [
  "The result: the mean time water spends in the tank falls from 39 to 25 hours, and every 5 L/h leak found saves 3.6 m³ of water a month.",
  "Our main indicator is the building's night leak rate; alongside it we track tank water age.",
 ]),
 ("s10.png", [
  "Our most critical assumption: a small leak can be measured from the pump's stop time.",
  "On hackathon day we will open a leak on a 12-volt booster pump rig, weigh the true flow and compare it live with the model's estimate.",
 ]),
 ("end.png", [
  "NABIZ: to keep building water fresh and plumbing leak-free. Thank you!",
 ]),
]

XF = 0.7  # crossfade seconds

def dur(line):
    return round(max(2.6, len(line) / 15.5 + 0.5), 2)

def scene_caption_len(lines):
    return round(sum(dur(l) for l in lines), 2)
