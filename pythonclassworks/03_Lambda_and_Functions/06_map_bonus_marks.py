# 06 map bonus marks
# Apply a short anonymous function to the supplied values.

marks=list(map(int,input("enter student marks:").split()))
eligible=list(map(lambda mark: mark>=80,marks))

print("all marks",marks)
print("Scholarship list",eligible)
