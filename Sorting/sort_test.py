from randomArrayGen.random_array_gen import gen_rand_arr
from .insertion_sort import insertion_sort
import copy

def test(
    max_iter: int,
    N: int, 
    lo: int,
    hi: int
):
    count = 0
    for i in range(max_iter):
        test_case = gen_rand_arr(N, lo, hi)

        test_case1 = copy.deepcopy(test_case)
        test_case2 = copy.deepcopy(test_case)

        ans1 = insertion_sort(test_case1)
        ans2 = sorted(test_case2)

        if ans1 != ans2:
            print(f"Test Case failed! test_case: {test_case}, ans1: {ans1}, ans2:{ans2}")
            count += 1

    print(f"Finished! {count} out of {max_iter} tests failed")

test(1000, 50, -10^5, 10^5)