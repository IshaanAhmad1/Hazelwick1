import random
word_list = ["Phone", "Rings", "Plane", "Floor", "Adieu", "Corks", "Lanes", "Crack", "Bricks", "Trait", "Bloat", "Deeds", "Greet", "Flame", "Train", "Phase", "Mates", "Table", "Audio", "Where", "While", "Ports", "Pawns", "Psych"]
word = random.choice(word_list)
guess = ""
attempts = 0
tally = 0
total_correct_word = ""
total_word = ""
a = 0
while attempts <= 6:
    print("_ "*len(guess), end="")
    guess = input("Guess a letter: ")
    if len(guess) == 1:
        for i in range(len(word)):
            for j in range(len(total_correct_word)):
                if total_correct_word[j] == word[i]:
                    a = j
                    break
            if guess != word[i]:
                tally+=1
            else:
                total_correct_word = total_correct_word + word[i]
    else:
        print("That guess is not one character. Try again.")
    if tally == len(word):
        attempts+=1
    tally = 0
print(total_word)