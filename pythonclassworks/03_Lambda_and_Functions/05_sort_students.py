# 05 sort students
# Apply a short anonymous function to the supplied values.

students=[("Suresh",85),("Mahesh",75),("mohan",79),("roshin",89)]
students=sorted(students,key=lambda student: student[1],reverse=True)

print("Students sorted by marks")
for student in students:
    print(student)
