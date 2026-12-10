import random
word_list = ["Phone", "Rings", "Plane", "Floor", "Adieu", "Corks", "Lanes", "Crack", "Bricks", "Trait", "Bloat", "Deeds", "Greet", "Flame", "Train", "Phase", "Mates", "Table", "Audio", "Where", "While", "Ports", "Pawns", "Psych"]
word = random.choice(word_list)
guess = ""
attempts = 0
tally = 0
while attempts <= 6:
    print("_ "*len(word), end = (""))
    guess = input("Guess a letter: ")
    for i in range(len(word)):
        if len(guess) == 1:
            if guess != word[i]:
                tally+=1
        if tally == len(word):
            attempts+=1
    tally = 0