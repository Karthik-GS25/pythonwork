# 05 read characters
# Use student.txt in the current working directory.

file = open("student.txt", 'r')
content = file.read(10) # the read(n) method reads n characters
print(content)
file.close()
