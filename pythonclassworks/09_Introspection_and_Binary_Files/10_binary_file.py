# 10 binary file

data = bytes([65, 66, 67, 68, 69])
# wb writes bytes and rb reads bytes.
with open("student.bin", "wb") as file:
    file.write(data)
with open("student.bin", "rb") as file:
    data = file.read()
print(data)
print("Number of bytes:", len(data))
