class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        n = len(nums)
        dp = {}

        def solve(i, total):

            if i == n:
                if total == target:
                    return 1
                return 0

            key = str(i) + "_" + str(total)

            if key in dp:
                return dp[key]

            res = solve(i+1,total+nums[i]) + solve(i+1,total-nums[i])
            dp[key] = res
            return res

        return solve(0, 0)