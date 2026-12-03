# 04 map names and marks
# Apply a short anonymous function to the supplied values.

marks=list(map(int,input("enter student marks:").split()))
names=list(map(str,input("Enter student names:").split()))
eligible=list(map(lambda mark, name: (name, mark >= 80), marks, names))

print("all marks",marks)
print("Scholarship list",eligible)
