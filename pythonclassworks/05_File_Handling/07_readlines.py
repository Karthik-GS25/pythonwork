# 07 readlines
# Use student.txt in the current working directory.

file = open("student.txt", 'r')
lines = file.readlines() # this returns a list of strings as you can see this in the output.
print(lines)
file.close()
