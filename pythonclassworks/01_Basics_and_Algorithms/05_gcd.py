# 05 gcd

# Find the greatest common divisor of two integers.
a = abs(int(input("First number: ")))
b = abs(int(input("Second number: ")))
# Euclidean algorithm: repeat until the remainder is zero.
while b != 0:
    a, b = b, a % b
print("GCD:", a)
