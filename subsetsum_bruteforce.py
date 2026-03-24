from itertools import combinations

def subsetsum_bruteforce(S, T):
    """
    Résolution du problème SUBSETSUM par force brute.

    On teste tous les sous-ensembles possibles de S
    et on vérifie si l'un d'eux a une somme égale à T.
    """

    n = len(S)

    # On teste toutes les tailles possibles de sous-ensembles
    for taille in range(n + 1):

        # Générer tous les sous-ensembles de taille donnée
        for subset in combinations(S, taille):

            # Vérifier la somme
            if sum(subset) == T:
                return True, list(subset)

    # Aucun sous-ensemble ne donne la somme T
    return False, []
