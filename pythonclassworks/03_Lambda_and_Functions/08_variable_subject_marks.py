# 08 variable subject marks
# Completed the unfinished classroom example; grade boundaries follow its stated thresholds.

def calculate(subject):
    # Each subject is marked out of 100.
    total = sum(subject)
    percentage = total / len(subject)
    if percentage < 35:
        grade = "F"
    elif percentage < 45:
        grade = "C"
    elif percentage < 70:
        grade = "B"
    elif percentage < 80:
        grade = "A"
    elif percentage < 90:
        grade = "A+"
    else:
        grade = "O"
    return total, percentage, grade

marks = list(map(float, input("Enter marks: ").split()))
if marks:
    total, percentage, grade = calculate(marks)
    print("Total:", total, "Percentage:", percentage, "Grade:", grade)
else:
    print("Enter at least one mark")
