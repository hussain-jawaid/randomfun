def factorial(n):
    """Calculate the factorial of a non-negative integer n via recursion."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

n = int(input("Enter a non-negative integer to calculate its factorial: "))
n_factorial = factorial(n)
print(f"The factorial of {n} is: {n_factorial}")