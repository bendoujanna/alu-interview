#!/usr/bin/python3
"""
Module 0-minoperations
Calculates the fewest number of operations needed to result
in exactly n H characters in the file.
"""


def minOperations(n):
    """
    Calculates the fewest number of operations needed to result
    in exactly n H characters in the file.

    Args:
        n (int): The target number of characters.

    Returns:
        int: The minimum number of operations, or 0 if n is impossible.
    """
    if n <= 1:
        return 0

    ops = 0
    divisor = 2

    while n > 1:
        # Check if n is divisible by the current divisor
        while n % divisor == 0:
            # If divisible, we add the divisor to operations
            # (Copy All + (divisor-1) Pastes)
            ops += divisor
            n //= divisor
        divisor += 1

    return ops
