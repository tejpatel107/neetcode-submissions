class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        
        intervals.sort(key = lambda x:x[0])
        size = [float('inf')] * len(queries)
        for i in range(len(queries)):

            for left, right in intervals:

                if left <= queries[i] <= right:
                    size[i] = min(size[i],right-left+1)
            
            if size[i] == float('inf'):
                size[i] = -1
        
        return size