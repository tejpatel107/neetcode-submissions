class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        closestHeap = []

        for point in points:
            x, y = point
            distance = x**2 + y**2
            heapq.heappush(closestHeap, (-distance, point))
        
        while len(closestHeap) > k:
            heapq.heappop(closestHeap)
        print(closestHeap)
        res = []

        for (_,point) in closestHeap:
            res.append(point)

        return res


