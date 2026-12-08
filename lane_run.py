"""Cross eight checkpoints while a drone predicts your next lane."""
from collections import deque


def predict(history):
    # Favor the most recent choice when frequencies tie.
    return max(reversed(history), key=history.count)


def play():
    history = deque([2], maxlen=4)
    shields = 3
    for gate in range(1, 9):
        blocked = predict(history)
        print(f"Gate {gate}/8 | Shields {shields} | Recent lanes {list(history)}")
        while True:
            move = input("Choose lane 1, 2, 3 (q quits)> ").strip()
            if move == "q":
                return
            if move in ("1", "2", "3"):
                break
            print("Choose a listed lane.")
        lane = int(move)
        history.append(lane)
        if lane == blocked:
            shields -= 1
            print(f"Intercepted in lane {blocked}!")
        else:
            print(f"Clear! Drone covered lane {blocked}.")
        if shields == 0:
            print("Run over.")
            return
    print(f"Finish line! Shields remaining: {shields}")


if __name__ == "__main__":
    play()
