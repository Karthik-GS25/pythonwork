# 05 factorial tail recursion
# Python does not optimize tail recursion; use small inputs.

# factorial using tail recursion

def factorial(n, result=1):
    if n == 0 or n == 1:
        return result
    else:
        print(f"value = {n}, result = {result}")
        return factorial(n - 1, n * result)

print("The Factorial of 5 is: ",factorial(5, 1))
