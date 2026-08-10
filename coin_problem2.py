"""
Largest Amount that Cannot Be Paid with 5- and 7-Coins
Imagine we have only 5- and 7-coins. One can prove that any large enough integer amount can be paid using only such coins. Yet clearly we cannot pay any of numbers 1, 2, 3, 4, 6, 8, 9 with our coins. What is the maximum amount that cannot be paid?
"""

def largest_unpayable_amount():
    """Return the largest amount that cannot be paid with 5- and 7-coins."""
    # The largest unpayable amount can be found using the formula:
    # (5 * 7) - 5 - 7 = 35 - 12 = 23
    return (5 * 7) - 5 - 7

print(largest_unpayable_amount())