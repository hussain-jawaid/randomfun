import random

def roll_dice(n):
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