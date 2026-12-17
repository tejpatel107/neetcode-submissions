class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.nums, num)
        self.nums.sort()

    def findMedian(self) -> float:
        n = len(self.nums)

        if n < 1:
            return 0
        
        if n % 2:
            return self.nums[n//2]
        else:
            idx2 = n // 2
            idx1 = (n // 2) - 1
            num = round((self.nums[idx1] + self.nums[idx2])/2,1)
            return num