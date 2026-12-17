class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        maxHeap = [] # [6, 4, 3, 2, 2]

        for stone in stones:
            heapq.heappush(maxHeap, -stone)
        print(maxHeap)
        
        while len(maxHeap) >= 2:
            
            x,y = -heapq.heappop(maxHeap), -heapq.heappop(maxHeap)
            
            if x > y:
                heapq.heappush(maxHeap,-(x-y))
            elif x < y:
                heapq.heappush(maxHeap,-(y-x))
            
        print(maxHeap)
            
            
        return -maxHeap[0] if maxHeap else 0