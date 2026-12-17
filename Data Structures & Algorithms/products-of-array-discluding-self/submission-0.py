class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = [0] * len(nums)

        if nums.count(0) > 1:
            return res
        elif nums.count(0) == 1:
            index = nums.index(0)
            prefix = 1
            for num in nums[:index]:
                prefix *= num
            postfix = 1
            for num in nums[index+1:]:
                postfix *= num 
            res[index] = prefix*postfix
            return res
        else:
            product = 1
            for num in nums:
                product *= num
            
            for i in range(len(nums)):
                res[i] = int(product/nums[i])
            return res