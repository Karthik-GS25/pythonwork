# 04 factorial recursion
# Python does not optimize tail recursion; use small inputs.

# factorial

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print("the factorial of 5 is: ", factorial(5))
