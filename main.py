# Version 1: Simple greeting
def greet(name):
    return f"Hello, {name}! Welcome to SCD Lab."


print(greet("Muhammad Ahmad Mushtaq"))


# Version 2: Added simple addition function
def add(a, b):
    return a + b


print("2 + 3 =", add(2, 3))


# Added on 'feature' branch: check if a number is even
def is_even(n):
    return n % 2 == 0


print("Is 10 even?", is_even(10))


# Added on 'feature-multiply' branch: simple multiplication
def multiply(a, b):
    return a * b


print("3 * 4 =", multiply(3, 4))
