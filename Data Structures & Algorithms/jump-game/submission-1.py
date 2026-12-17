class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        def jump(idx):

            if idx >= n - 1:
                return True

            for i in range(1,nums[idx]+1):

                if jump(idx+i):
                    return True

            return False

        return jump(0)