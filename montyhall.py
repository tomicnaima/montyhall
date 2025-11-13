######################################################
#author: Naima Tomic
#Date: 13.11.2025
#Monty Hall
######################################################
import random

print("Willkommen zum Monty Hall Spiel, wo du ein Auto gewinnen kannst!")
print("1. Tür")
print("2. Tür")
print("3. Tür")

respond = int(input("Wähle eine Tür (1-3): "))

# randomly place the car behind one of the doors.
random_winner_door = random.choice([1, 2, 3])

# Monty opens a door that is not the chosen nor the winning door
if respond == random_winner_door:
    # Monty opens a random door that is not the chosen door.
    opened_door = random.choice([d for d in [1, 2, 3] if d != respond])
else:
    # if you're wrong, monty opens the wrong door
    opened_door = [d for d in [1, 2, 3] if d != respond and d != random_winner_door][0]

print(f"Hinter Tür {opened_door} befindet sich kein Auto.")

# Player decides whether to switch or stay
switch = input("Willst du die Tür wechseln? (j/n): ").strip().lower()

if switch == 'j':
    # switch to the only closed door
    final_choice = [d for d in [1, 2, 3] if d != respond and d != opened_door][0]
else:
    final_choice = respond

# Determine if the player won
if final_choice == random_winner_door:
    print(f"Gewonnen! Das Auto war hinter Tür {random_winner_door}.")
else:
    print(f"Verloren. Das Auto war hinter Tür {random_winner_door}.")
