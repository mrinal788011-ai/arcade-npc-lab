"""First to three points wins. The rival learns your move transitions."""
from collections import Counter, defaultdict
import random

BEATS = {"dash": "feint", "guard": "dash", "feint": "guard"}


def play():
    history = defaultdict(Counter)
    previous = None
    player = rival = 0
    while max(player, rival) < 3:
        observed = history[previous]
        if observed:
            prediction = observed.most_common(1)[0][0]
            counter = next(move for move in BEATS if BEATS[move] == prediction)
        else:
            counter = random.choice(list(BEATS))
        move = input("dash / guard / feint (q quits)> ").strip().lower()
        if move == "q":
            return
        if move not in BEATS:
            print("Choose a listed move.")
            continue
        history[previous][move] += 1
        previous = move
        if BEATS[move] == counter:
            player += 1
        elif BEATS[counter] == move:
            rival += 1
        print(f"Rival chose {counter}. Score: you {player}, rival {rival}")
    print("You win!" if player == 3 else "Rival wins!")


if __name__ == "__main__":
    play()
