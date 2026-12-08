# Arcade NPC Lab

Two short terminal games where the opponent learns from your inputs. Both run with Python 3.8+ and the standard library.

## Pattern Duel

Run `python duel.py`. Dash beats feint, feint beats guard, and guard beats dash. Ties score zero. First to three wins. The rival tracks which move usually follows your last move and picks its counter before you enter your choice. Try a repeating sequence, then break it.

## Lane Run

Run `python lane_run.py`. Pick lane 1, 2 or 3 at each checkpoint. The drone blocks your most frequent lane across the last four choices, breaking ties in favor of the latest. It starts with one observation of lane 2. Reach gate eight with at least one shield. Try comparing a fixed lane against a rotation.

Type `q` to quit either game. On Windows, `py` can replace `python`. Both opponents learn only within the current session.
