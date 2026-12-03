# 06 statistics
# Practice the module functions and their use.

import statistics

marks = list(map(int, input("Enter the marks: ").split()))

print("\n------ statistics analysis ------")
print("Marks: ", marks)
print("Mean: ", statistics.mean(marks))
print("Median: ", statistics.median(marks))
print("Mode: ", statistics.mode(marks))
if len(marks) > 1:
    print("Standard Deviation: ", statistics.stdev(marks))
