class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        minCost = float('inf')
        step1_cost, step2_cost = 0, 0
        
        for i in range(2,len(cost)+1):

            minCost = min(cost[i-1] + step1_cost, cost[i-2] + step2_cost)
            step2_cost = step1_cost
            step1_cost = minCost

        return minCost