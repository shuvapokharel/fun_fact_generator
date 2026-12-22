
import random

facts = [
    "Tomato are fruits",
    "Bananas are berries",
    "The Eiffel Tower can grow taller in summer.",
    "Honey never spoils."
]

def get_random_fact():
    fact = random.choice(facts)
    print("Do you know?")
    print(fact)

get_random_fact();

