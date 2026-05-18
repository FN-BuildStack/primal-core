from src.primality import is_prime

def test_small_primes():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in primes:
        assert is_prime(p) is True

def test_small_composites():
    composites = [0, 1, 4, 6, 8, 9, 10, 12, 14, 15, 21, 25]
    for c in composites:
        assert is_prime(c) is False

def test_large_prime():
    # Un número primo grande conocido
    large_prime = 104395301
    assert is_prime(large_prime) is True

def test_large_composite():
    # Un número compuesto grande
    large_composite = 104395301 * 17
    assert is_prime(large_composite) is False
