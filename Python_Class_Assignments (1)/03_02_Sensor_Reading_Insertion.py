# Assignment 3 - Exception Handling, Scenario 2: Sensor Reading Insertion
# Install NumPy if needed: pip install numpy
import numpy as np

readings = np.array([10, 20, 30, 40, 50])
print("Original array:", readings)

try:
    # Insertion at len(readings) adds the value at the end.
    position = int(input("Enter insertion position (0-5): "))
    if position < 0 or position > len(readings):
        raise IndexError("Invalid insertion position")

    value = input("Enter new sensor reading: ").strip()
    # isdigit rejects letters, decimal points and negative signs.
    if not value.isdigit():
        raise ValueError("Enter digits only")

    # np.insert returns a new array.
    readings = np.insert(readings, position, int(value))
    print("Updated array:", readings)

except ValueError as e:
    print("ValueError:", e)
except IndexError as e:
    print("IndexError:", e)
finally:
    print("Sensor reading insertion completed")
