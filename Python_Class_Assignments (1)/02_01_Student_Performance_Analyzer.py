# Assignment 2 - Modules, Scenario 1: Student Performance Analyzer
import statistics
import random
import datetime
from collections import Counter
from functools import reduce

students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

print("Current Date:", datetime.date.today().strftime("%d-%m-%Y"))
averages = {}
grades = []

for name, marks in students.items():
    # reduce adds the marks one by one; mean finds the average.
    total = reduce(lambda x, y: x + y, marks)
    avg = statistics.mean(marks)
    averages[name] = avg

    # Assign grades based on the average.
    if avg >= 90:
        grade = "A+"
    elif avg >= 80:
        grade = "A"
    elif avg >= 70:
        grade = "B"
    else:
        grade = "C"
    grades.append(grade)
    print(f"{name}: Total = {total}, Average = {avg:.2f}, Grade = {grade}")

# Compare dictionary values instead of student names.
topper = max(averages, key=averages.get)
print("Highest Average:", topper, round(averages[topper], 2))

# Randomly choose a student and count the number of each grade.
print("Random Student:", random.choice(list(students)))
print("Grade Summary:", dict(Counter(grades)))
