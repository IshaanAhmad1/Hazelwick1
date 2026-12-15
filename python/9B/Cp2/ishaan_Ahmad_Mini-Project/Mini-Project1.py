import random
word_list = ["Phone", "Rings", "Plane", "Floor", "Adieu", "Corks", "Lanes", "Crack", "Bricks", "Trait", "Bloat", "Deeds", "Greet", "Flame", "Train", "Phase", "Mates", "Table", "Audio", "Where", "While", "Ports", "Pawns", "Psych"]
word = random.choice(word_list)
guess = ""
attempts = 0
tally = 0
total_correct_word = ""
total_word = ""
a = "_ "*len(word)
while attempts <= 6:
    print(a, end="")
    guess = input("Guess a letter: ")
    if len(guess) == 1:
        for i in range(len(word)):
            for h in range(len(total_word)):
                if total_word[h] == guess:
                    print("This letter has already been guessed.")
                    break
            for j in range(len(total_correct_word)):
                if total_correct_word[j] == word[i]:
                    a.replace(a[2*i+1], word[i]) 
            if guess != word[i]:
                tally+=1
            else:
                total_correct_word = total_correct_word + word[i]
        total_word += guess
    else:
        print("That guess is not one character. Try again.")
    if tally == len(word):
        attempts+=1
    tally = 0
print(total_word)