class Solution:
    def jump(self, nums: List[int]) -> int:
        
        n = len(nums)
        memo = {i:float('inf') for i in range(n)}

        def count(idx):

            if idx >= n - 1: 
                return 0

            if nums[idx] == 0:
                return float('inf')

            if memo[idx] != float('inf'):
                return memo[idx]

            for i in range(1,nums[idx]+1):
                memo[idx] = min(memo[idx],1 + count(idx+i))
            
            return memo[idx]
            
        memo[0] = count(0)
        return memo[0] if memo[0] != float('inf') else -1