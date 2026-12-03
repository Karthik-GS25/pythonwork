# 06 readline
# Use student.txt in the current working directory.

file = open("student.txt", 'r')
line = file.readline()
print(line)
file.close()
