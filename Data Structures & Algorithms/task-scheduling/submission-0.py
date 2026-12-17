class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        freq = { }
        for task in tasks:
            freq[task] = freq.get(task,0) + 1

        max_heap = []
        for task, value in freq.items():
            heapq.heappush(max_heap, -value)
        # print(max_heap)
        time = 0
        
        while max_heap:
            
            currFreq = []

            for i in range(n+1):
                if len(max_heap) > 0:
                    val = -1 * heapq.heappop(max_heap)
                    val -= 1
                    currFreq.append(val)

            for val in currFreq:
                if val != 0:
                    heapq.heappush(max_heap, -val)

            if not max_heap:
                time += len(currFreq)
            else:
                time += n+1

        return time 