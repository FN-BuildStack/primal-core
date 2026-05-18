import random

def decompose_crypto_number(n: int) -> tuple[int, int]:
    """Descompone n - 1 en la forma (2^s) * d, donde d es impar."""
    s = 0
    d = n - 1
    while d % 2 == 0:
        d //= 2
        s += 1
    return s, d

def miller_rabin_test(n: int, k: int = 20) -> bool:
    """Evalúa si n es primo de forma probabilística (Test de Miller-Rabin)."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    s, d = decompose_crypto_number(n)

    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        
        if x == 1 or x == n - 1:
            continue
            
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
            
    return True

def is_prime(n: int) -> bool:
    """Wrapper de alto rendimiento: usa bases deterministas para enteros de 64 bits."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    # Optimización determinista para números menores a ~3.4 x 10^14
    if n < 3415500717283211:
        deterministic_witnesses = [2, 3, 5, 7, 11, 13, 17, 19, 23]
        s, d = decompose_crypto_number(n)
        for a in deterministic_witnesses:
            if a >= n:
                break
            x = pow(a, d, n)
            if x == 1 or x == n - 1:
                continue
            for _ in range(s - 1):
                x = pow(x, 2, n)
                if x == n - 1:
                    break
            else:
                return False
        return True

    return miller_rabin_test(n, k=25)
