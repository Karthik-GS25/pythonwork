# 16 counter generator
# Demonstrate the classroom concept with a small example.

def counter(start, end):
    for i in range(start, end + 1):
        yield i  # Pause here and resume at the next request.

for number in counter(1, 5):
    print(number, end=" ")
