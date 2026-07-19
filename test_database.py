from src.database import store_facts, get_facts

facts = [
    "Cricket has 11 players in each team.",
    "Football is played with 11 players.",
    "Tennis uses a racket."
]

store_facts(facts)

print(get_facts("cricket"))