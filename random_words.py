import random

def words(n: int, beginning: str):
    with open("words.txt") as file:
        parts = []
        choice = []
        for line in file:
            line = line.strip()
            parts = line.split()
            for word in parts:
                if word.startswith(beginning):
                    choice.append(word)
    word_list = random.sample(choice, n)
    if n > len(choice):
        raise ValueError
    return word_list
    
