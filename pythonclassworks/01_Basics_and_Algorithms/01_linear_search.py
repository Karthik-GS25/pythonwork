# 01 linear search
# Check each element until the target is found.

nums = [25, 10, 45, 18, 70]
target = 45

found = False

for num in nums:
    if num == target:
        found = True
        break

if found:
    print(f"found the number {num} inside the nums array!")
else:
    print("not found")
