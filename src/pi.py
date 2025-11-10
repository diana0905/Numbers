import numpy as np
import math
from decimal import Decimal, getcontext

def compute_pi(digits: int) -> str:
    getcontext().prec = digits + 5

    pi = Decimal(0)
    k = 0
    while k < 5 * digits // 14 + 1:
        num = Decimal((-1) ** k) * Decimal(math.factorial(6 * k)) * (13591409 + 545140134 * k)
        den = Decimal(math.factorial(3 * k)) * (Decimal(math.factorial(k)) ** 3) * (Decimal(640320) ** (3 * k))
        pi += num / den
        k += 1

    pi = pi * Decimal(12) / (Decimal(640320).sqrt()**3)
    pi = 1 / pi

    pi_str = format(pi, f".{digits}f")
    return pi_str

def run():
    print('Please enter a number and have the program generate PI up to that number places.')
    number = input()
    int_number = int(number)

    if int_number < 16 :
        pi_str = f"{np.pi:.{int_number}f}"
    else:
        pi_str = compute_pi(int_number)

    print(pi_str)

if __name__ == "__main__":
    run()