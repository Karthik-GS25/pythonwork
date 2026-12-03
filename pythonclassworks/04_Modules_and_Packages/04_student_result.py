# 04 student result
# Calculate results using imported functions.

from student_result_27_08 import calculate_total
from student_result_27_08 import calculate_percentage
from student_result_27_08 import calculate_grade

n = int(input("Enter the number of subjects: "))

marks = []
for i in range(n):
    mark = float(input(f"Enter the marks for the subject {i + 1}: "))
    marks.append(mark)

if marks:
    print("Total:", calculate_total(marks))
    percentage = calculate_percentage(marks)
    print("Percentage:", percentage)
    print("Grade:", calculate_grade(percentage))
