# 07 fibonacci tail recursion
# Python does not optimize tail recursion; use small inputs.

# fibbonacci using tail recursion

def Fibonacci(n, a=0, b=1):
    if n == 0:
        return a
    elif n == 1:
        return b
    else:
        print(f"fibonacci(n({n}), a({a}), b({b}))")
        return Fibonacci(n - 1, b, a + b)

print("The 10th Fibonacci number is: ",Fibonacci(10, 0, 1))
