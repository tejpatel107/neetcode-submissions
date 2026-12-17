class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []

        subset = []

        def dfs(i, total):

            if i >= len(nums) or total > target:
                return 
            elif total == target:
                res.append(subset.copy())
                return

            total += nums[i]
            subset.append(nums[i])
            dfs(i, total)
            total -= nums[i]
            subset.pop()
            dfs(i + 1,total)
        
        dfs(0,0)
        return res