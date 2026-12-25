**To:** imece@imece.com
**Subject:** Water AI Hackathon - Project Idea: NABIZ
**Attachments:** NABIZ_Project_Idea_Canvas.pdf, NABIZ_Project_Idea.pdf

---

Hello,

Please find attached NABIZ, our project idea for the Buildings track of the Water AI Hackathon 2026.

What is NABIZ?
The booster pump in an apartment basement starts and stops as its pressure vessel empties. Those beats are the building's water pulse. Without adding a new meter, NABIZ learns the building's usage fingerprint from this data (pump start/stop times and pressure) and does two things:
1. It finds night leaks and shows their flow (L/h), monthly cost (TL) and type (pipe or toilet cistern).
2. From the same data it suggests a tank level: when outage risk rises it says "fill the tank". Water does not sit in the tank longer than needed, and the building does not run dry during a cut.
NABIZ is designed as an add-on module for Wilo-Monitor; the decision always stays with the manager.

Attachments and links
- Attachment 1: Project idea canvas (short answers to the 8 questions)
- Attachment 2: Presentation (the same questions in detail, with sources and simulation, 10 pages)
- Introduction video (about 3 min): https://sayko89.github.io/willo/video/
- Live prototype and simulations: https://sayko89.github.io/willo/
- Project repository (code, experiments, sources): https://github.com/sayko89/willo

What have we tested so far?
- In simulation we estimated the leak rate with 10% error; the simple "volume divided by time" method has 131% error.
- We also tried the method in building and usage conditions we had not designed it for: 97% of leaks of 10 L/h and above were found.
- In a pilot survey of 9 people (managers, technical staff, plumber, residents), 8 found the weekly water report useful; 4 had already experienced a leak or a float valve failure.

Unverified information is marked as an "assumption" in the canvas; the numeric results come from simulation. In the final we plan to test the idea live on a 12 V booster pump rig, measuring the true flow by weight.

Thank you for your consideration.

Best regards,
NABIZ
