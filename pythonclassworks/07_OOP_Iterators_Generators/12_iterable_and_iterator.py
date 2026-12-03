# 12 iterable and iterator
# Demonstrate the classroom concept with a small example.

# day 17 - 09 - 2026 thursday Python lab in N202

numbers = [1, 2, 3, 4, 5]
for i in numbers:
    print(i,end=" ")

iterator_m=iter(numbers)
while True:
    try:
        print(next(iterator_m),end=" ")
    except StopIteration as a:
        print(a )
        break
