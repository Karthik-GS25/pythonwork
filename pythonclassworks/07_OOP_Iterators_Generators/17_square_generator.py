# 17 square generator
# Demonstrate the classroom concept with a small example.

print("\nUsing looping with the counter generator:")
def squares(n):
    for i in range(1, n + 1):
        yield i * i

for number in squares(5): # number is a iteratable object
    print(number, end=" ")

print("\nUsing next() with the squares generator:")
gen = squares(5) # iterator object
print(next(gen))  # Output: 1
print(next(gen))  # Output: 4
print(next(gen))  # Output: 9
print(next(gen))  # Output: 16 # one output at a time
