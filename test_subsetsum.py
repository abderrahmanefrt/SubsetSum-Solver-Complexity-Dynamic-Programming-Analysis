import time
from subsetsum_bruteforce import subsetsum_bruteforce
from subsetsum_dp import subsetsum_dp
from verify_subsetsum import verify_subsetsum


def run_case(S, T, name=None, expected=None):
	print(f"\n--- Case: {name or ''} S={S} T={T} expected={expected}")

	print("BRUTE FORCE")
	start = time.time()
	res_bf, subset_bf = subsetsum_bruteforce(S, T)
	end = time.time()
	ok_bf = verify_subsetsum(S, T, subset_bf) and res_bf == (subset_bf != [])
	print(" Résultat:", res_bf)
	print(" Solution:", subset_bf)
	print(" Temps:", end - start)
	print(" Vérification:", verify_subsetsum(S, T, subset_bf))

	print("DP")
	start = time.time()
	res_dp, subset_dp = subsetsum_dp(S, T)
	end = time.time()
	ok_dp = verify_subsetsum(S, T, subset_dp) and res_dp == (subset_dp != [])
	print(" Résultat:", res_dp)
	print(" Solution:", subset_dp)
	print(" Temps:", end - start)
	print(" Vérification:", verify_subsetsum(S, T, subset_dp))

	if expected is not None:
		assert res_bf == expected, f"Bruteforce mismatch for {S},{T}"
		assert res_dp == expected, f"DP mismatch for {S},{T}"


if __name__ == '__main__':
	# Cas fournis
	run_case([3, 5, 7, 10], 15, name='example', expected=True)

	# Cas limites et variations
	run_case([], 0, name='empty_zero', expected=True)
	run_case([0, 0, 0], 0, name='zeros_target_zero', expected=True)
	run_case([1, 1], 2, name='duplicates_exact', expected=True)
	run_case([2, 4, 6], 1, name='impossible_small_target', expected=False)
	run_case([5], 10, name='too_large_target', expected=False)

	# Vérification des multiplicités (subset invalide)
	print('\n--- Multiplicity check')
	S = [1]
	T = 2
	bad_subset = [1, 1]
	print('verify_subsetsum should be False for', bad_subset, '->', verify_subsetsum(S, T, bad_subset))

	print('\nAll tests executed (some use assertions).')
