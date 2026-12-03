# 07 arithmetic match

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
    match choice:
        case 1:
            print(a + b)
        case 2:
            print(a - b)
        case 3:
            print(a * b)
        case 4:
            print(a % b)
        case 5:
            print(a / b)
