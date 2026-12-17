class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) == 0:
            return 0
        maxLen = 1
        temp = list(set(nums))
        temp.sort()
        res = 1
        for i in range(1,len(temp)):

            if temp[i] - 1 == temp[i-1]:
                maxLen += 1
            else:
                maxLen = 1

            res = max(maxLen, res)            
            
        return res
