class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        n = len(nums)

        def solve(i, total):

            if i == n:
                if total == target:
                    return 1
                return 0

            # if total + sum(nums[i:]) == target:
            #     return 1

            res = solve(i+1,total+nums[i]) + solve(i+1,total-nums[i])

            return res

        return solve(0, 0)