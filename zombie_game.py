import random
import time

print("=" * 50)
print("      HORROR SCENE")
print("=" * 50)

print("Fog surrounds you...")
time.sleep(1)
print("You are standing in a dark forest.")
time.sleep(1)
print("You hear footsteps behind you...")
time.sleep(1)

health = 100
score = 0

while health > 0 and score < 50:
    print("\n---------- HORROR SCENE ----------")
    print(f"Health: {health}")
    print(f"Score: {score}")
    print("\nWhat will you do?")
    print("1. Explore the forest")
    print("2. Search for an exit")
    print("3. Run away")
    print("4. Quit game")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("You found an old wooden door!")
        print("You search for the key...")
        if score >= 20:
            print("The door opens!")
            score += 20
        else:
            print("The door is locked!")
            print("You need more keys.")

    elif choice == "2":
        print("You run through the fog...")
        chance = random.randint(1, 2)
        if chance == 1:
            print("A zombie nearly catches you!")
            health -= 30
            print("You lost 30 health.")
        else:
            print("You escaped into a safer area.")
            score += 10

    elif choice == "3":
        event = random.randint(1, 3)
        if event == 1:
            print("A zombie appears from the fog!")
            print("You lost 25 health.")
            health -= 25
        elif event == 2:
            print("You found a mysterious key!")
            score += 10
            print("Score +10")
        else:
            print("The forest is completely silent...")
            print("You hear something moving nearby...")

    elif choice == "4":
        print("You quit the game.")
        break

    else:
        print("Invalid choice! Enter 1, 2, 3 or 4.")

print("\n" + "=" * 50)
print("      GAME OVER")
print("=" * 50)

if score >= 50:
    print("YOU ESCAPED!")
    print("You survived the horror scene.")
elif health <= 0:
    print("The forest has defeated you.")

print(f"Final Score: {score}")
print(f"Remaining Health: {max(health, 0)}")
print("=" * 50)