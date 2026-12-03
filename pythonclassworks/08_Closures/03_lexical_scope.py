# 03 lexical scope
# A nested function can access variables from its enclosing scope.

#lexical scope
college="Amrita University"#gobal scope

def create_result(student_name):#student_name is free variable
    course="MCA"#enclosing scope

    def display_result(marks):# marks is local parameters
        result="Pass" if marks >= 40 else "Fail"
        print("Student:",student_name)# student_name
        print("Course:",course)#print() built-in
        print("college:",college)#result is local scope
        print("result:",result)#not local or
        print("Python:",python_version)
    return display_result

python_version="Python 3.13"
result=create_result("Shantha")
result(85)
