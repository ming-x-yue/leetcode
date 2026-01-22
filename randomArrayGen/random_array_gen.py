import random

def gen_rand_arr(
    N: int, 
    lo: int,
    hi: int,
):
    """
    Args:
    N: generate arrays of size in range [0, N]
    lo, hi: generate arrays with int in range [lo, hi]; ex: [-1, -2]

    Returns:
    list: a list of values in range [lo, hi] with size in range [0, N]

    """
    return [random.randint(lo, hi) for _ in range(random.randint(0, N))]

print(gen_rand_arr(10, 0, 10^5))