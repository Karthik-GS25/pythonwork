# 03 writelines
# Use student.txt in the current working directory.

student = ["Mazda\n", "BMW\n", "Toyota\n", "Rolls Royce\n", "TVS\n", "Tata\n"]
file = open("student.txt", 'w')
file.writelines(student)
file.close()
