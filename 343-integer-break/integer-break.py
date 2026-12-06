class Solution:
    def integerBreak(self, n: int) -> int:
        # dp[i] = max(dp[i], j * dp[i-j])
        dp = [1] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i):
                dp[i] = max(dp[i], j * dp[i-j], j * (i - j))
            print(f"dp[{i}]={dp[i]}")
        print(dp)
        return dp[-1]
