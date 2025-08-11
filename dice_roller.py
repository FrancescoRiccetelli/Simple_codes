import random

def roll(die: str):
    die_A = [3, 3, 3, 3, 3, 6]
    die_B = [2, 2, 2, 5, 5, 5]
    die_C = [1, 4, 4, 4, 4, 4]
    
    if die == "A":
        return random.choice(die_A)
    elif die == "B":
        return random.choice(die_B)
    elif die == "C":
        return random.choice(die_C)

def play(die1: str, die2: str, times: int):
    win = 0
    draw = 0
    loss = 0

    for _ in range(times):
        roll_die1 = roll(die1)
        roll_die2 = roll(die2)
        
        # Confronto dei lanci
        if roll_die1 > roll_die2:
            win += 1
        elif roll_die1 == roll_die2:
            draw += 1
        else:
            loss += 1

    results = (win, loss, draw)
    return results

