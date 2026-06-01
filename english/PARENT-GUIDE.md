# Parent Guide

## What this project is

An Arduino + RC522 RFID reader. Tap a card → something happens. Different cards trigger different LED patterns. The hardware is simple. The thinking it requires is not.

The deeper structure is the same as hotel key cards, office badges, and bus passes: physical object has an identity, system reads it, system checks permissions, system produces an output.

## Project philosophy (worth reading)

The project is designed around constraint. No accounts. One active thread. Preloaded materials only. AI as a support tool with a specific scope, not an open chat box.

The goal is not to finish fast. The goal is an environment where the kid's own thinking is the path of least resistance — where progress requires actually working through a problem rather than simulating activity.

Physical lab notebook is non-negotiable. It supports memory, prediction, debugging, and revision. It also turns a vague "messing with electronics" session into a traceable process.

## The file structure

```
📁 RFID-Project/
  ├── START-HERE.html          ← open this first, everything else lives inside it
  ├── PARENT-GUIDE.md          ← this file
  ├── code/
  │   ├── 01_UID_Reader.ino    ← first upload (reads card IDs only)
  │   └── 02_Card_System.ino  ← base template (dashboard generates the real version)
  ├── reference/
  │   ├── WIRING.md
  │   ├── TROUBLESHOOTING.md
  │   └── UPGRADE-IDEAS.md
  └── data/
      ├── cards.json
      ├── ledger.json
      └── simulator.py        ← phase 2, after hardware works
```

One rule: the kid starts at `START-HERE.html` and follows it in order. It has checkboxes, inline code with copy buttons, and a UID recorder that generates the card system code automatically.

## Before the session

**Hardware checklist:**
- Arduino board + USB cable (data cable, not charge-only)
- RC522 RFID reader
- Green and red LEDs + 2 resistors
- Jumper wires + breadboard
- 3 RFID cards or key fobs

**Software checklist:**
- Arduino IDE installed
- Board + port visible in Arduino IDE
- MFRC522 library installed (Sketch → Manage Libraries → search MFRC522)
- `START-HERE.html` open in a browser

**Environment:**
- Physical notebook and pen on the desk — not optional
- Browser open to `START-HERE.html` and nothing else
- No open internet tabs

## Session goal (realistic)

**Minimum win:**
- RFID reader wired
- `01_UID_Reader.ino` uploaded
- At least one card UID printed in Serial Monitor
- UIDs recorded in notebook and in the dashboard's UID Recorder
- Session notes written by hand

**Strong win:**
- All three cards working
- Unknown card triggers error blink
- One upgrade built

Do not chase strong win if minimum win isn't done. Baseline first, expansion after.

## Your role during the session

The project is designed for semi-independent work. Your job is not to solve problems — it's to prevent the session from dissolving.

**If stuck, ask:**
- "What is the smallest next check?"
- "What was the last thing that definitely worked?"
- "Change one thing, then test again."
- "Write down what happened before you change anything else."

**If he wants to branch out:**
- "Get this step working first, then we can talk about that."

**Don't:**
- Debug everything at once
- Jump to advanced fixes before checking basics (cable → board → port → one wire → library)
- Let the session expand into the Python simulator before hardware works
- Introduce new ideas while one thing is broken

## If something breaks — triage order

1. Is the USB cable connected and is it a data cable?
2. Correct board selected in Arduino IDE?
3. Correct port selected?
4. One wire loose or wrong?
5. MFRC522 library installed?
6. Retry upload

That covers ~90% of first-session failures.

## After the session

Good stopping point:
- One card reading successfully
- UIDs written in notebook
- One clear next step written in notebook

The notebook entry for "next step" is what makes the next session start fast.

## Optional: fully offline AI with Ollama

The copilot in `START-HERE.html` opens a new Claude.ai chat by default. This is the simplest path for most families — no shared history, no parent account visible to the child.

If you prefer fully offline, no-account AI, Ollama runs a local language model on your computer. Nothing leaves your machine.

**Requirements:** Mac, Windows, or Linux. At least 8GB RAM (16GB recommended).

**Setup (one time, ~10 minutes):**
1. Go to [ollama.com](https://ollama.com) and download the installer
2. Install and open Ollama
3. Open Terminal and run: `ollama pull llama3`
4. Test it: `ollama run llama3`

**How the child uses it:**
- Copy the full prompt from the dashboard (the "Copy full prompt" button)
- Open Terminal, run: `ollama run llama3`
- Paste the prompt and press Enter
- Continue the conversation in the same Terminal window
- Close Terminal when the problem is solved

**Tradeoff:** The response quality is lower than Claude, and it requires using Terminal — which adds friction but also teaches something. Up to you whether that tradeoff is worth it for your setup.
