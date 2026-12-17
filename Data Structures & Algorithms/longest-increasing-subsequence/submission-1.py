class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        dp = []

        for i in range(len(nums)):
            dp.append([-1]*len(nums))

        def solve(idx, prev):

            if idx >= len(nums):
                return 0

            if dp[idx][prev] != -1:
                return dp[idx][prev]
            
            res = 0
            if prev == -1 or nums[idx] > nums[prev]:
                res = 1 + solve(idx+1, idx)
            
            res = max(res, solve(idx+1,prev))
            dp[idx][prev] = res
            return res
        
        return solve(0,-1)