class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        n = len(prices)

        if n < 2:
            return 0

        dp = [0] * n
        dp[0] = 0
        dp[1] = max(0, prices[1] - prices[0])

        for i in range(2, n):

            dp[i] = dp[i-1]

            for j in range(0, i):
                
                prev_profit = dp[j-2] if j >= 2 else 0    
                dp[i] = max(dp[i], prices[i] - prices[j] + prev_profit)

        return dp[-1]

        