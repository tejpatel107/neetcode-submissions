class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        def solve(idx, prev):

            if idx >= len(nums):
                return 0

            res = 0
            if prev == -1 or nums[idx] > nums[prev]:
                res = 1 + solve(idx+1, idx)
            
            res = max(res, solve(idx+1,prev))
            return res
        
        return solve(0,-1)