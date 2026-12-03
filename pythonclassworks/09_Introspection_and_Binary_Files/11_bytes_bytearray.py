# 11 bytes bytearray

# understanding bytes and bytearray
data = bytes([65, 66, 67]) # bytes cannot be modified after creation
print("Bytes: ", data)
# data[0] = 90
# print("Modified bytes: ", data)

mutable_array = bytearray([65, 66, 67])
mutable_array[0] = 90
print("Modified bytearray: ", mutable_array)
print("As text: ", mutable_array.decode("ascii"))
