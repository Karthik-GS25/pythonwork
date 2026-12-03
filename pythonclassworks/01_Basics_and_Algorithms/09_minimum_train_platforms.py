# 09 minimum train platforms
# Sort arrival and departure times; count overlapping trains. Equal times release a platform first.

n = int(input())
arrival = []
departure = []

# Read arrival time and duration of each stop.
for i in range(n):
    start, stop = map(int, input().split())
    arrival.append(start)
    departure.append(start + stop)

if n <= 0:
    print(0)
    raise SystemExit

arrival.sort()
departure.sort()

i = 1  # next arrival time (2nd train)
j = 0  # earliest departing (1st train)

platform = 1
max_platform = 1

while i < n and j < n:
    if arrival[i] < departure[j]:
        platform += 1
        max_platform = max(max_platform, platform)
        i += 1
    else:
        platform -= 1
        j += 1

print(max_platform)
