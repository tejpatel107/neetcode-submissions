class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda x:x[0])
        i = 0
        j = i + 1
        count = 0
        while j < len(intervals):

            if intervals[i][1] > intervals[j][0]:
                
                if intervals[i][1] > intervals[j][1]:
                    i = j
                    j += 1
                    count += 1
                else:
                    j += 1
                    count += 1
            else:            
                i = j
                j += 1

        return count