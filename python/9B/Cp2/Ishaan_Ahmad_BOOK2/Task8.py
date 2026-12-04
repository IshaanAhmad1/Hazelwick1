shop = ["milk", "bread", "baked beans", "bananas", "butter", "battleships"]
want = input("Enter your item: ")
num = 0
for i in range (0,5):
    if shop[i] == want:
        print("Your item is on the list in number", (i+1))
        num = num + 17
        a = i

if num == 0:
    print("Your item is not on the list.")
    choice = input("Do you want to add this to the list?")
    if choice == "yes":
        shop.append(want)
else:
    choice = input("Do you want to delete this from the list?")
    if choice == "yes":
        del shop[a]
    else:
        choice2 = input("Do you want to replace this with something else?")
        if choice2 == "yes":
            want2 = input("What do you want to change it to?")
            shop[a] = want2

print(shop)