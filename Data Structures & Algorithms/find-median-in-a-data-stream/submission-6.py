class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []
        self.count = 0

    def addNum(self, num: int) -> None:
        self.count += 1

        if len(self.maxHeap) == 0 or num <= (-1 * self.maxHeap[0]):
            heapq.heappush(self.maxHeap,-num)
        else:
            heapq.heappush(self.minHeap,num)

        if len(self.maxHeap) - len(self.minHeap) > 1:
            heapq.heappush(self.minHeap, -heapq.heappop(self.maxHeap))
        elif len(self.maxHeap) < len(self.minHeap):
            heapq.heappush(self.maxHeap, -heapq.heappop(self.minHeap))

        print(self.maxHeap, self.minHeap)


    def findMedian(self) -> float:
    
        if self.count < 1:
            return 0

        if self.count % 2:
            return -self.maxHeap[0]
        else:
            a, b = -self.maxHeap[0], self.minHeap[0]
            return (a+b)/2
            