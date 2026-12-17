class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        queue = deque()
        res = []
        l, r = 0, 0
        
        while r < len(nums):

            while queue and queue[-1] < nums[r]:
                queue.pop()
            queue.append(nums[r])

            if r >= k and nums[r-k] == queue[0]:
                queue.popleft()

            if r + 1 >= k:
                res.append(queue[0])
                l += 1
                
            r += 1

        return res

