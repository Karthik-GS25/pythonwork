# 21 generator execution
# Demonstrate the classroom concept with a small example.

def numbers():
    print("Starting generator\n")
    for i in range(1, 4):
        print("Producing: ", i)
        yield i

print("Creating Generator: ")
g = numbers()

print("Generator created\n")
print("Requesting first value")
print(next(g))

print("Requesting second value")
print(next(g))

print("Requesting third value")
print(next(g))

# print("Requesting first value\n")
# print(next(g)) # stopIterator error
