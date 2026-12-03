# 13 iterator comparison
# Demonstrate the classroom concept with a small example.

numbers = [1, 2, 3, 4, 5]
# numbers is an iterable object
iterator_m = iter(numbers)

# iterator_m is an iterator object
print(next(iterator_m))
print("\nDifference Between Iterable and Iterator Objects")
print("-" * 70)
print(f"{'Iterable Object':<25} | {'Iterator Object':<40}")
print("-" * 70)
print(f"{'Can be iterated over':<25} | {'Produces values one at a time':<40}")
print(f"{'Uses __iter__()':<25} | {'Uses __iter__() and __next__()':<40}")
print(f"{'Example: numbers':<25} | {'Example: iterator_m':<40}")
print(f"{'Can create an iterator':<25} | {'Maintains current state':<40}")
print("-" * 70)
