class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        n = len(prices)
        memo = {}

        def calc(i, buy, sell):
            
            if i > n-1:
                return prices[sell[0]] - prices[buy[0]]

            if (buy,sell) in memo:
                return memo[(buy,sell)]

            profit = 0
            print(i, buy, sell)
            if sell[1]:
                if prices[sell[0]] - prices[buy[0]] > 0:
                    profit = prices[sell[0]] - prices[buy[0]]
                profit += calc(i + 1, (i, False), (i, False))
            elif buy[1]:
                profit += max(calc(i + 1, buy, (i,True)), calc(i + 1, buy, (i, False)))
            else:
                profit += max(calc(i + 1, (i,True), (i,False)), calc(i + 1, (i,False), (i,False)))

            memo[(buy,sell)] = profit
            return profit

        memo[0] = calc(0, (-1,False), (-1,False))
        return memo[0] if memo[0] > 0 else 0