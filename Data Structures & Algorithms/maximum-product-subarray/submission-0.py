class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        prefix, suffix = 1, 1
        maxProduct = float('-inf')
        n = len(nums)
        for i in range(n):

            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1

            prefix  *= nums[i]
            suffix *= nums[n-i-1]
            maxProduct = max(maxProduct, max(prefix,suffix))

        return maxProduct