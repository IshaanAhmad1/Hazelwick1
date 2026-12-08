import random
word_list = ["Phone", "Rings", "Plane", "Floor", "Adieu", "Corks", "Lanes", "Crack", "Bricks", "Trait", "Bloat", "Deeds", "Greet", "Flame", "Train", "Phase", "Mates", "Table", "Audio", "Where", "While", "Ports", "Pawns"]
word = random.choice(word_list)
guess = ""
attempts = 0
while attempts <= 6:
    for i in range(len(word)):
        guess = input("Guess a letter: ")
        if len(guess) == 1:
            if guess == word[i]:
                a = i
            else:
                attempts +=1