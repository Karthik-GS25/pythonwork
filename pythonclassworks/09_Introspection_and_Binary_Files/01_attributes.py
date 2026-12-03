# 01 attributes

class Student:
    name = "Sudhi"
    def display(self):
        pass

student = Student()
field = input("Enter attribute name: ")
value = input("Enter attribute value: ")
setattr(student, field, value)
print("Updated Value: ", getattr(student, field))
print("Student has attribute:", hasattr(student, field))

for i in dir(Student): #filter only attributes and methods defined
    if not i.startswith("__"):
        print("", i)

# delete attribute from the same object
if hasattr(student, field):
    delattr(student, field)
    print(f"Attribute '{field}' deleted sucessfully")

print(f"Student has attribute: ", hasattr(student, field))
print(dir(student))
print(callable(Student))
print(callable(Student.display))
print(callable(Student.name))
