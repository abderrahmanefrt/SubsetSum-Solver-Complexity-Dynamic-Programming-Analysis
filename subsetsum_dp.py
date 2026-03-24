def subsetsum_dp(S, T):
    """
    Résolution du problème SUBSETSUM par programmation dynamique.

    dp[i][t] = True si on peut obtenir la somme t
               en utilisant les i premiers éléments de S.
    """

    n = len(S)

    # Création de la table DP
    dp = [[False for _ in range(T + 1)] for _ in range(n + 1)]

    # Cas de base : somme 0 toujours possible avec 0 élément
    dp[0][0] = True

    # Remplissage de la table
    for i in range(1, n + 1):
        for t in range(T + 1):

            # Cas 1 : on n'utilise pas l'élément S[i-1]
            dp[i][t] = dp[i - 1][t]

            # Cas 2 : on utilise l'élément S[i-1] si possible
            if t >= S[i - 1]:
                dp[i][t] = dp[i][t] or dp[i - 1][t - S[i - 1]]

    # Si la somme T est impossible
    if not dp[n][T]:
        return False, []

    # Reconstruction du sous-ensemble solution
    subset = []
    i = n
    t = T

    while i > 0 and t > 0:
        if dp[i - 1][t]:
            i -= 1
        else:
            subset.append(S[i - 1])
            t -= S[i - 1]
            i -= 1

    return True, subset
