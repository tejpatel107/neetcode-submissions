class Solution:
    def jump(self, nums: List[int]) -> int:
        
        n = len(nums)
        dp = [float('inf')] * n  # Initialize DP array with infinity
        dp[0] = 0  # Starting point requires 0 jumps
        
        for i in range(n):
            for j in range(1, nums[i] + 1):  # Explore all possible jumps from i
                if i + j < n:
                    dp[i + j] = min(dp[i + j], dp[i] + 1)
        
        return dp[-1]  # The minimum jumps needed to reach the last index