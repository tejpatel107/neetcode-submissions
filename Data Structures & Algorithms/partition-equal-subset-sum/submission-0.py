class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        
        if total % 2 == 0:
            memo = {}
            def solve(idx, count, prefix):
                
                if idx == len(nums):
                    if count == len(nums): 
                        return False
                    return prefix == total//2
                
                if prefix == total//2:
                    return True
                
                if (idx,prefix) in memo:
                    return memo[(idx,prefix)]

                memo[(idx,prefix)] = (solve(idx + 1, count + 1, prefix + nums[idx]) or
                                    solve(idx + 1, count, prefix))
                return memo[(idx,prefix)]

            return solve(0,0,0)

        return False