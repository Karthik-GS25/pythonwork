# 04 read file
# Use student.txt in the current working directory.

file = open("student.txt", 'r')
content = file.read()
print(content)
file.close()
