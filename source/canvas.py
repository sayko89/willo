"""Build the one-page project idea canvas (8 questions). Usage: python source/canvas.py out.pdf"""
import sys

from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONTS = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("R", FONTS + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("B", FONTS + "DejaVuSans-Bold.ttf"))
W, H = 1190.55, 1683.78
INK, TEAL, MIST, MUTED = (0.04, 0.18, 0.2), (0.06, 0.49, 0.51), (0.91, 0.96, 0.96), (0.3, 0.42, 0.43)
M, GAP = 60, 24

BOXES = [
 ("Problem", "Which concrete water problem do we address, and where?",
  "Water cuts (6 months of night cuts in 13 districts of İzmir, restricted supply in Ankara) made apartment buildings depend on basement tanks, and water standing in a tank degrades (Diyarbakır, 200 homes: coliform-positive samples 35% at the tank inlet, 52% at the outlet). Night leaks also reach the shared bill unseen: 5 L/h ≈ 3.6 m³ and ≈241 TL a month."),
 ("Target user and need", "Who uses the solution first, and what do they struggle with?",
  "First the property management company and the building manager (complexes with SiBoost first, then buildings with simple pumps). They fill the tank by hand after a cut is announced and look for leaks after the bill arrives. In a pilot survey (9 people: managers, technical staff, plumber, residents) 8 found the weekly report useful and 4 had had a leak or float valve failure; willingness to pay is an assumption (3 yes, 4 depends on price)."),
 ("Current approach and its gap", "How is the problem handled today, and where does that fall short?",
  "A float valve always fills the tank to the top; systems such as Keraflo Tanktronic set the level from a manually entered schedule, ignoring outage risk and how long water has been stored. Pumps such as Grundfos SCALA2 and DAB Esybox give only a yes/no leak alarm; the leak's flow, cost and type (pipe or toilet cistern) stay unknown."),
 ("Proposed solution", "When and how is the solution used?",
  "NABIZ is an add-on module for Wilo-Monitor: every Monday the manager sees the \u201cbuilding water report\u201d on their phone; the night leak comes as L/h, TL/month and type (pipe or cistern) and goes straight to the plumber as a work order. The same data gives a second benefit: a \u201cfill the tank\u201d suggestion when outage risk rises and \u201clower the level\u201d when it falls; the manager decides."),
 ("Role of AI", "What concrete job does AI do, and what does it add over a simpler method?",
  "It learns the building's usage fingerprint from pump start/stop times, pressure and tank level: it learns the outage pattern and suggests a tank level, separates night use from the leak to measure its flow, and classifies it as pipe or cistern. In simulation the flow error is 10% (131% for the simple \u201cpumped volume / time\u201d method) and type accuracy 97%; when the cut schedule changed, a fixed schedule left 6 times more dry hours."),
 ("Data and feasibility", "What data, tools or infrastructure are needed, and what is still unverified?",
  "The Wilo SC2.0 control unit provides pressure, the pump running bit and the start counter over Modbus TCP as standard; 1-minute counter data is enough (88% detection in simulation). Extra hardware: tank level sensor + motorised valve. Not verified (assumption): Wilo-Monitor data interval, SCe zero-flow threshold, access to real building data."),
 ("Expected water impact", "What changes in water use, and which indicator tracks it?",
  "The mean time water spends in the tank falls from 39 to 25 hours compared with a float valve (simulation), and every 5 L/h leak found saves 3.6 m³ of water a month. Main indicator: the building's night leak rate (L/h), alongside tank water age (hours)."),
 ("First test", "Which assumption must hold, and how is it tested on hackathon day?",
  "Assumption: a 5–50 L/h leak can be measured from the pump's stop time despite night use. In simulation, 97% of leaks ≥10 L/h were found even in a building and usage the estimator was not designed for; the limit grows with vessel size (20 L/h with a 100 L vessel). On hackathon day we open a leak with a needle valve on a 12 V rig, weigh the true flow and compare it live with the estimate."),
]


def draw(c, text, font, size, x, y, w, color):
    c.setFillColorRGB(*color)
    c.setFont(font, size)
    for line in simpleSplit(text, font, size, w):
        c.drawString(x, y, line)
        y -= size * 1.38
    return y


def main(out):
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle("NABIZ — Project Idea Canvas")
    c.setFillColorRGB(*INK)
    c.roundRect(M, H - 230, W - 2 * M, 170, 14, stroke=0, fill=1)
    draw(c, "WATER AI HACKATHON 2026 · BUILDINGS TRACK", "B", 15, M + 28, H - 100, 900, (0.18, 0.77, 0.78))
    draw(c, "NABIZ: Smart building water from booster pump data", "B", 32, M + 28, H - 148, 1040, (1, 1, 1))
    draw(c, "Project idea canvas. Unverified points are marked as assumptions; numeric results come from simulation.",
         "R", 14, M + 28, H - 190, 1040, (0.84, 0.93, 0.93))
    bw, bh = (W - 2 * M - GAP) / 2, 318
    for i, (title, question, answer) in enumerate(BOXES):
        x = M + (i % 2) * (bw + GAP)
        top = H - 260 - (i // 2) * (bh + GAP)
        c.setStrokeColorRGB(*TEAL)
        c.setLineWidth(1.2)
        c.setFillColorRGB(1, 1, 1)
        c.roundRect(x, top - bh, bw, bh, 12, stroke=1, fill=1)
        c.setFillColorRGB(*MIST)
        c.roundRect(x + 12, top - 48, bw - 24, 36, 6, stroke=0, fill=1)
        draw(c, f"{i + 1:02d}  {title}", "B", 17, x + 24, top - 36, bw - 48, INK)
        y = draw(c, question, "R", 13, x + 24, top - 72, bw - 48, MUTED)
        y = draw(c, answer, "R", 14, x + 24, y - 10, bw - 48, INK)
        if y < top - bh:
            sys.exit(f"does not fit: {title}")
    c.save()


if __name__ == "__main__":
    main(sys.argv[1])
