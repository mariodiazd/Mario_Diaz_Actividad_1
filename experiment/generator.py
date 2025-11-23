# experiment/generator.py
import random

ALPHABET = "ACGT"

def generate_string(n: int, alphabet: str = ALPHABET) -> str:
    return "".join(random.choice(alphabet) for _ in range(n))