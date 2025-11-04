# Short Report — Turn‑Based Arena (Rule‑Based Opponent)

## 1) Game Definition
A 1‑D arena duel. Each actor has **HP**, **stamina**, **position x**. Actions:
attack (if within 3m), step forward/back, rest, retreat+rest. Distance gates
attacks; stamina gates movement/attacks.

## 2) AI Design (Rules)
Chosen option: **Rule‑Based Opponent for a Turn‑Based Game**. The policy is a
compact `if/elif/else` tree with short English comments. It reacts to:
- **Range**: outside range → move in; inside but too close with risk → step back.
- **Stamina**: low → rest; compare vs rival to avoid bad trades.
- **HP**: prefers **leg** as finisher (HP≤30), otherwise **body** as safe default,
  and **head** only if behind or rival is stamina‑starved.
- **Risk**: avoids attacking if post‑attack stamina would be too low vs rival.

## 3) Development
Language: Python. No external game assets. Runs in terminal. File roles:
`game.py` (mechanics), `ai.py` (policy), `main.py` (loop + narration).

## 4) Test/Evaluation
- **Sanity runs**: Verified that policy does not spam attacks when stamina is low,
  and does not trade badly when rival stamina is higher.
- **Edge cases**: Very close range with low stamina → retreat; far range with
  enough stamina → advance. Low enemy HP → finisher selection triggers.
- **Outcome variance**: Small randomness in hit rolls and tie‑breaks keeps play varied.

## 5) Challenges
- Balancing simple rules to feel “human” without ML/RL.
- Avoiding loops (e.g., over‑retreating) while keeping code short and readable.

## 6) Notes
This submission includes **GitHub repo + README + short report**. The design
matches the midterm **Project Option 3** and required tasks.
