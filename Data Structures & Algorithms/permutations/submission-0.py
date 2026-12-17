class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        def dfs(idx, comb):

            if idx == len(nums):
                return
            elif len(comb) == len(nums) and comb not in res:
                res.append(comb[:])
                return
            
            # comb.append(nums[i])
            for i in range(len(nums)):
                if nums[i] not in comb:
                    comb.append(nums[i])
                    dfs(i,comb)
                    comb.pop()
            
            dfs(idx+1,comb)

        dfs(0,[])
        return res
        