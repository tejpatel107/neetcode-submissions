"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        if not intervals:
            return 0

        intervals.sort(key = lambda x:x.start)
        days = 0
        daysDict = {}
        i = 0

        for i in range(len(intervals)):

            addedToADay = False
            for day, end in daysDict.items():
                if intervals[i].start >= end:
                    daysDict[day] = intervals[i].end 
                    addedToADay = True
                    break
                
            if not addedToADay:
                days += 1
                daysDict[days] = intervals[i].end

        return days