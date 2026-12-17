class Solution:

    def rob1(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return nums[-1]

        dp = [0] * (len(nums) + 1) 
        dp[0] = 0
        dp[1] = nums[0]
        for i in range(2,len(nums)+1):
            
            steal = nums[i-1] + dp[i-2]
            skip = dp[i-1]

            dp[i] = max(steal,skip)

        return dp[-1]

    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[-1]
        
        return max(self.rob1(nums[:len(nums)-1]),self.rob1(nums[1:]))
        