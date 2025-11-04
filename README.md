# Turn‑Based Arena — Rule‑Based Opponent (CENG3511 Midterm)

A minimal turn‑based duel where you fight a **human‑like opponent** that uses
a **rule‑based decision policy** (risk‑aware if/else heuristics). The game runs
in the terminal; no external assets required.

> Method: **Rule‑Based Opponent for a Turn‑Based Game** (Project Option 3)

## Features
- Simple arena with distance, stamina, HP.
- Player: attack / step in / step back / rest / retreat+rest.
- Opponent: context‑aware policy (range, stamina, trade risk, finisher logic).
- Deterministic core with light randomness (`random.Random` seeded per run).

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Python 3.10+ recommended.

## Run
```bash
python main.py
```

## Files
- `game.py` — core mechanics (state, moves, distance, attacks, printing).
- `ai.py` — opponent policy (pure `if/elif/else` rules, short comments).
- `main.py` — CLI loop, hides "AI" wording in logs (uses “Opponent”).

## How the AI plays (brief)
1. **Low stamina** → rest (if close: step back then rest).  
2. **Out of range** → step in if enough stamina; else rest.  
3. **In range but worse stamina** → step back and rest.  
4. **Attack** when affordable; picks **leg (finisher)** at low enemy HP,  
   otherwise **body (safe)**, and **head (risky)** only when behind or rival tired.

## Repro / Seeds
Add `--seed N` pattern if desired; currently `random.Random()` is used in `main.py`.

## License
MIT — see `LICENSE`.
