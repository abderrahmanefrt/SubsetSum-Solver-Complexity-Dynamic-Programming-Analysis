import random

def generate_subsetsum_instance(n, max_value, max_target):
    """
    Génère une instance aléatoire du problème SUBSETSUM.
    """
    S = [random.randint(1, max_value) for _ in range(n)]
    T = random.randint(1, max_target)
    return S, T
