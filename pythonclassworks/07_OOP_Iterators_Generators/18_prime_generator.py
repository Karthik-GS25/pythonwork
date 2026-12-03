# 18 prime generator
# Demonstrate the classroom concept with a small example.

# using generator for prime numbers function Basically creating a generator function to yield prime numbers within a specified range. The generator will check each number in the range and yield it if it is prime.

def prime_numbers(start, end):
    for num in range(start, end + 1):
        if num > 1:  # prime numbers are greater than 1
            for i in range(2, int(num**0.5) + 1):
                if (num % i) == 0:
                    break
            else:
                yield num

obj = prime_numbers(10, 50)
print("\nPrime numbers between 10 and 50:")
for prime in obj:
    print(prime, end=" ")

print()

# using next() with the prime_numbers generator
gen = prime_numbers(10, 50)
print("\nUsing next() with the prime_numbers generator:")
print(next(gen))  # Output: 11
print(next(gen))  # Output: 13
print(next(gen))  # Output: 17
print(next(gen))  # Output: 19
print(next(gen))  # Output: 23
