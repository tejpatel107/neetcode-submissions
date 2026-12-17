class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        n = len(prices)
        memo = {}

        def calc(i, buy):
            
            if i > n-1:
                return 0

            if (i,buy) in memo:
                return memo[(i,buy)]

            profit = 0
            
            if buy:

                bought = calc(i + 1, False) - prices[i]
                passed = calc(i+1,True)
                profit = max(bought,passed,profit)
            
            else:

                sold = prices[i] + calc(i + 2, True)
                passed = calc(i + 1, False)
                profit = max(sold,passed,profit)

            memo[(i,buy)] = profit
            return profit

        return calc(0, True)