class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        memo = {}

        def jump(idx):

            if idx >= n - 1:
                return True

            if idx in memo:
                return memo[idx]

            for i in range(1,nums[idx]+1):
                memo[idx+i] = jump(idx+i)
                if memo[idx+i]:
                    return True

            return False

        return jump(0)