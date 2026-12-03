# 06 sum tail recursion
# Python does not optimize tail recursion; use small inputs.

# sum of n numbers using tail recursion

def sum_of_n_numbers(n, result=0):
    if n == 0:
        return result
    else:
        print(f"value = {n}, result = {result}")
        return sum_of_n_numbers(n - 1, n + result)

print("The sum of first 10 numbers is: ",sum_of_n_numbers(10, 0))
