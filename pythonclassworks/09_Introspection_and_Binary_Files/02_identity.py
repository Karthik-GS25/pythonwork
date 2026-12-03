# 02 identity

# ID example
a = [10, 20, 30]
b = a
c = [10, 20, 30]

print("ID of a: ", id(a))
print("ID of b: ", id(b))
print("ID of c: ", id(c))

print("a and b are the same object: ", a is b)
print("a and c are the same object: ", a is c)
print("a and c have same Identity: ", id(a) == id(c))
print("a and c have same conctents: ", a == c)

# Do not use id() to compare the content of the objects
# Use == for value equality and is for identity
