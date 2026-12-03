# 02 assertion

def calculate_average(numbers):
    assert len(numbers) > 0, "The list of numbers cannot be empty."

    return sum(numbers) / len(numbers)

numbers = [10, 20, -10, 30, -1]
average = calculate_average(numbers)
print(f"The average is: {average}")

numbers_empty = []
try:
    calculate_average(numbers_empty)
except AssertionError as error:
    print(error)
