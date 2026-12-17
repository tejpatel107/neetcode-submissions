class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []
        self.count = 0

    def addNum(self, num: int) -> None:
        self.count += 1
        if len(self.maxHeap) - len(self.minHeap) == 0:
            heapq.heappush(self.minHeap,num)
            heapq.heappush(self.maxHeap, -heapq.heappop(self.minHeap))
        elif len(self.maxHeap) - len(self.minHeap) > 0:
            heapq.heappush(self.minHeap, num)
            if self.minHeap[0] < (-self.maxHeap[0]):
                a, b = heapq.heappop(self.minHeap),  -heapq.heappop(self.maxHeap)
                heapq.heappush(self.maxHeap,-a)
                heapq.heappush(self.minHeap,b)

    def findMedian(self) -> float:
    
        if self.count < 1:
            return 0

        if self.count % 2:
            return -self.maxHeap[0]
        else:
            a, b = -self.maxHeap[0], self.minHeap[0]
            print(a,b)
            return (a+b)/2