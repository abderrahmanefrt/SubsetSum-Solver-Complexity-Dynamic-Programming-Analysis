from collections import Counter


def verify_subsetsum(S, T, subset):
    """
    Vérifie si 'subset' est une solution valide du problème SUBSETSUM.

    - Vérifie que chaque élément du `subset` apparaît au plus autant de fois
      qu'il n'apparaît dans `S` (vérification des multiplicités).
    - Vérifie que la somme des éléments du `subset` est égale à `T`.

    S      : liste d'entiers (ensemble de départ)
    T      : somme cible
    subset : sous-ensemble proposé comme solution
    """

    # Compter les occurrences pour gérer les multiplicités
    s_count = Counter(S)
    sub_count = Counter(subset)

    for element, cnt in sub_count.items():
        if s_count.get(element, 0) < cnt:
            return False

    return sum(subset) == T
