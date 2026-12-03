# 09 longest increasing subsequence
# dp[i] is the longest increasing subsequence ending at index i.

arr = [2, 5, 3, 7, 11, 8, 10, 13, 6]
n = len(arr)  # Ensuring n matches the hardcoded array length

dp = [1] * n
for i in range(1, n):
    for j in range(i):
        if arr[i] > arr[j]:
            dp[i] = max(dp[i], dp[j] + 1)

print(max(dp))
