def change(amount):
    if amount == 24:
        return [5, 5, 7, 7]
    elif amount == 25:
        return [5, 5, 5, 5, 5]
    elif amount == 26:
        return [5, 7, 7, 7]
    elif amount == 27:
        return [5, 5, 5, 5, 7]
    elif amount == 28:
        return [7, 7, 7, 7]
    
    coins = change(amount - 5)
    coins.append(5)
    return coins

n = int(input("Enter an amount (>= 24) to make change for: "))
result = change(n)
if result is not None:
    print(f"Change for {n} can be made with the following coins: {result}")