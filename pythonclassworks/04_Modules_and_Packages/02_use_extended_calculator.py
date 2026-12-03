# 02 use extended calculator
# Import the matching local module.

import calculator_27_08

a = float(input("Enter the first Number: "))
b = float(input("Enter the Second Number: "))

print(f"\nAddition: {calculator_27_08.addition(a,b)}")
print(f"Subtraction: {calculator_27_08.subtraction(a,b)}")
print(f"Multiplication: {calculator_27_08.multiplication(a,b)}")
print(f"Normal_divison: {calculator_27_08.normal_division(a,b)}")
print(f"power of: {calculator_27_08.power(a,b)}")
print(f"square_root: {calculator_27_08.square_root(a)}")
