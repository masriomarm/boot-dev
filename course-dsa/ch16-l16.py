import math


def prime_factors(n):
    factors = []
    remainder = False

    # Divide n by 2 as many times as you can evenly (no remainder). For each division, append a 2 to the list of prime factors.
    while not remainder:
        division = n // 2
        remainder = n - (division * 2)
        if not remainder:
            factors.append(2)
            n = division

    # By now n must be odd. Start a loop that iterates over all odd numbers from 3 to the square root of n inclusive. Use math.sqrt().
    for i in range(3, int(math.sqrt(n)) + 2, 2):
        # For each number i, if n can be divided evenly by i, then divide n by i and append i to the list. Repeat this (nested loop) until i can't divide evenly into n, then move on to the next i.
        division = n // i
        remainder = n - (division * i)
        while not remainder:
            factors.append(i)
            n = division
            division = n // i
            remainder = n - (division * i)

    if n > 2:
        factors.append(n)

    return factors
