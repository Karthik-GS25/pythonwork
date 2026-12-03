# 03 fibonacci tabulation
# Build the Fibonacci table from smaller values.

def fibbonacci(position):
    if position <= 2:
        print(1)
        return
    dp = [0] * position
    dp[0] = 1
    dp[1] = 1
    for i in range(2, position):
        dp[i] = dp[i - 1] + dp[i - 2]
    print(dp[-1])

fibbonacci(9)
