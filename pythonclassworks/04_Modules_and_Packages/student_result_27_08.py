# Student result 27 08
# Practice the module functions and their use.

def calculate_total(marks):
    return sum(marks)

def calculate_percentage(marks):
    return sum(marks) / len(marks)

def calculate_grade(percentage):
    if percentage >= 90 and percentage <= 100:
        return "O"
    elif percentage >= 70 and percentage < 90:
        return "A"
    elif percentage >= 50 and percentage < 70:
        return "B+"
    elif percentage >= 40 and percentage < 50:
        return "B"
    elif percentage >= 20 and percentage < 40:
        return "C"
    else:
        return "F"
