class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        def bs(low, high):

            if low > high:
                return -1

            mid = low + (high - low) // 2

            if target > nums[mid]:
                return bs(mid+1,high)
            if target < nums[mid]:
                return bs(low,mid-1)
            else:
                return mid

        return bs(0,len(nums)-1)