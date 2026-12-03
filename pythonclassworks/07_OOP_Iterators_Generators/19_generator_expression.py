# 19 generator expression
# Demonstrate the classroom concept with a small example.

# Even squares using generators Expression: generate squares of even numbers within a specified range using a generator expression. The generator will yield the square of each even number in the range.
even_squares = (x**2 for x in range(1, 21) if x % 2 == 0)
even_sqrs = [x**2 for x in range(1, 21) if x % 2 == 0] # provides list of even squares instead of a generator object

for number in even_squares:
    print(number, end=" ")
print(type(even_squares))  # Output: <class 'generator'>

for number in even_sqrs:
    print(number, end=" ")
print(type(even_sqrs))  # Output: <class 'list'>
