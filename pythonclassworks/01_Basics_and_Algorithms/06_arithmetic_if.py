# 06 arithmetic if

while True:
    print("1. Add  2. Subtract  3. Multiply  4. Modulus  5. Divide  0. Exit")
    choice = int(input("Choice: "))
    if choice in (0, 99):
        break
    if choice not in (1, 2, 3, 4, 5):
        print("Invalid choice")
        continue
    a = int(input("a: "))
    b = int(input("b: "))
    # Division and modulus are undefined when b is zero.
    if choice in (4, 5) and b == 0:
        print("Cannot divide by zero")
        continue
    if choice == 1:
        print(a + b)
    elif choice == 2:
        print(a - b)
    elif choice == 3:
        print(a * b)
    elif choice == 4:
        print(a % b)
    elif choice == 5:
        print(a / b)
