class Solution:
    def jump(self, nums: List[int]) -> int:
        
        jumps = 0
        n = len(nums)
        i = 0
        
        while i < n - 1: 
        
            land = i + nums[i]

            if land >= n - 1:
                jumps += 1
                break
            
            maxReach = -1
            for j in range(1,nums[i]+1):
                
                if i + j <= n - 1 and nums[i+j] + j >= maxReach:
                    maxReach = nums[i + j] + j
                    land = i + j

            i = land
            jumps += 1

        return jumps