# 04 grade calculator
# A nested function can access variables from its enclosing scope.

def create_grade_calculator(pass_marks):
    def calculate(marks):
        if marks >= pass_marks:
            return "Pass"
        else:
            return "Fail"
    return calculate
result_checker=create_grade_calculator(40)
ug_checker=create_grade_calculator(40)
pg_checker=create_grade_calculator(50)

print("raju:",result_checker(45))
print("Smitha:",pg_checker(85))
