# Constrained Learning: RFID Smart Card Project

A hardware project for gifted, distractible kids, designed around the idea that **the environment is the curriculum**.

This is the companion repository to the article [*The Constraint Is the Curriculum*](https://substack.com/home/post/p-200289113) on Substack. The project materials are free to use and adapt.

---

## What this is

An Arduino + RC522 RFID reader build for children (~8–12). Tap different cards, trigger different LED patterns. Simple hardware, but the foundation for real world engineering problems.

The deeper structure is the same as hotel key cards, office badges, and transit passes: a physical object has an identity, a system reads it, checks permissions, and produces an output.

This project is about building an environment where a child's own thinking is the path of least resistance — where the next move requires actually working through a problem, not simulating activity (for more on this topic, make sure to read the article)

---

## The design principles

**No accounts.** Account creation is where curiosity can drift off into distracted browsing. Everything lives in a bounded folder.

**One active project.** Not a buffet of enrichment, but one thread of attention.

**Preloaded resources only.** No open browsing. Every file the child needs is already there. An attempt to prevent distraction.

**AI as a tool in a workflow, not an escape hatch or a replacement for learning to think.** The project includes a structured AI copilot with four jobs: explain code, debug a problem, suggest the next test, make a checklist. There is no open chat box. Instead, the child constructs a deliberate prompt and sees exactly what gets sent (another alternative to this could be to download a local offline model).

**Physical lab notebook.** Writing by hand is part of the project, to encourage deeper thinking. Prediction → test → observe → revise. Make this a practice!

---

## Who this is for

Parents of technically curious kids who disappear into pseudo-activity — logins, tabs, generated outputs — without producing anything. Kids who have ideas but struggle to finish one thing before starting the next.

Also useful for: after-school programs, gifted education settings, parent-child project weekends.

Available in English and Hebrew.

---

## What's in the repo

```
RFID-Project/
  START-HERE.html          ← child's interactive dashboard (English)
  התחל-כאן.html            ← child's interactive dashboard (Hebrew)
  PARENT-GUIDE.md          ← parent reference, setup, session coaching
  מדריך-הורים.md           ← same, in Hebrew

  code/
    01_UID_Reader.ino       ← Stage 1: reads card UIDs, no LEDs
    02_Card_System.ino      ← Stage 2 base template

  reference/
    WIRING.md / חיווט.md
    TROUBLESHOOTING.md / פתרון-תקלות.md
    UPGRADE-IDEAS.md / רעיונות-שדרוג.md

  data/
    cards.json              ← card roles for Python simulator
    ledger.json             ← balances for Python simulator
    simulator.py            ← Phase 2 offline Python simulator
```

The child starts at `START-HERE.html`. It has:
- Checkable steps with progress saved in the browser
- Inline code with copy buttons, so they don't need to go hunting for files 
- A UID recorder that generates the complete card system code with real UIDs filled in
- Prediction prompts before each key action, reflection prompts after
- A structured AI copilot that builds deliberate prompts and opens them in a fresh Claude chat

---

## How to use it

1. Download the repo (green **Code** button → **Download ZIP**)
2. Unzip and open `START-HERE.html` in a browser
3. Read `PARENT-GUIDE.md` before the first session
4. Get the hardware (see below) and follow the dashboard in order

**Hardware needed (~$15–25 total):**
- Arduino Uno
- RC522 RFID reader module
- 2 LEDs (green + red) + 2 resistors
- Breadboard + jumper wires
- USB cable (data, not charge-only)
- 3 RFID cards or key fobs

---

## The AI copilot

The project includes a structured prompt builder — not an open chat interface. The child picks a mode (explain / debug / next test / checklist), fills in a short form, and sees the complete prompt before it's sent — including the system-level framing that constrains the AI's behavior. By default the prompt opens in your Claude account, but you can easily copy/paste the prompt into the LLM of your choice.

Each problem gets its own conversation. When the problem is solved, Claude tells the child to close the tab and return to the dashboard.

For fully offline use, the parent guide includes setup instructions for [Ollama](https://ollama.com) — a local AI that runs on your machine with no account required.

---

## The larger argument

Most conversations about kids and AI focus on safety or content. This project is focused on something different: **cognitive positioning**.

The question is not whether a child uses AI, but where you place it so that their thinking is still the necessary ingredient. An open chat interface at the center of a project makes the child's role optional. A constrained tool at the edge of a workflow keeps them in the driver's seat.

The full argument is in the article: [*The Constraint Is the Curriculum*](https://substack.com/home/post/p-200289113)

---

## Contributing / adapting

This is a starting point, not a finished product. If you adapt it for a different age group, language, or hardware setup — or build a second project in this series — I'd love to hear from you. Feel free to open a PR or reach out.

---

## About

Built by [Alexandra](https://substack.com/@yoursubstack) — deep tech product marketer and mom of 3.
