def change(amount):
    if amount < 8:
        return None
    if amount == 8:
        return [3, 5]
    elif amount == 9:
        return [3, 3, 3]
    elif amount == 10:
        return [5, 5]

    coins = change(amount - 3)
    coins.append(3)
    return coins

n = int(input("Enter an amount (>= 8) to make change for: "))
result = change(n)
if result is not None:
    print(f"Change for {n} can be made with the following coins: {result}")