class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        idxDict = {}

        for i in range(len(s)):

            if s[i] not in idxDict:
                idxDict[s[i]] = [i,i]
            else:
                idxDict[s[i]][1] = i
        
        print(idxDict)

        def mergeAndReturnLens(intervals):
            
            # prev = intervals[0][1]
            print(intervals)
            i = 1
            while i < len(intervals):

                if intervals[i][0] < intervals[i-1][1]:
                    intervals[i][0] = min(intervals[i][0], intervals[i-1][0])
                    intervals[i][1] = max(intervals[i][1], intervals[i-1][1])
                    intervals.pop(i-1)
                else:
                    i += 1

            print(intervals)
            res = [interval[1]-interval[0]+1 for interval in intervals]
            
            return res

        return mergeAndReturnLens(list(idxDict.values()))





