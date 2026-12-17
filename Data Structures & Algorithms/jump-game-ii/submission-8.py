class Solution:
    def jump(self, nums: List[int]) -> int:
        
        jumps = 0
        n = len(nums)
        landed = 0
        
        i = 0
        while i < n - 1: 
            maxReach = -1

            for j in range(1,nums[i]+1):
                
                if i + j == n - 1:
                    landed = i + j
                elif i + j < n - 1 and nums[i+j] >= maxReach:
                    maxReach = nums[i+j]
                    landed = i + j
            
            i = landed
            jumps += 1

        return jumps
            
        