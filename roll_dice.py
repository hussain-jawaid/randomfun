import random

def roll_dice(n):
    """
    This program was written to understand the basic concept of probability.
    It simulates rolling two dice n times to see how often we get double 6.
    
    The theoretical probability of getting double 6 is 1/36 ≈ 0.027 (2.7%).
    The goal is to see whether 100 rolls produce double 6 about 2–3 times.
    """
    count = 0

    for i in range(n):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2

        if total == 12:
            count += 1

    return count


n = int(input("How many times do you want to roll the dice? "))

count = roll_dice(n)

print("Number of times we got double 6:", count)