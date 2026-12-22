
import random

facts = [
    "Tomato are fruits",
    "Bananas are berries",
    "The Eiffel Tower can grow taller in summer.",
    "Honey never spoils."
]

def get_random_fact():
    fact = random.choice(facts)
    print("\nDo you know?")
    print(fact)

get_random_fact();

already_Knew=input("\nDid you already know this fact? (yes/no): ");

if already_Knew.lower() == "yes":
    print("I'm glad you already knew that fact!")
elif already_Knew.lower() == "no":
    print("I'm glad you learned something new!")
else:
    print("Please enter yes or no.")

print("\nThere are many more facts to discover! run again to learn more.")