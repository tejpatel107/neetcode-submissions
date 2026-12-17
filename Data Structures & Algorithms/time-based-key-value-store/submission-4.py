from sortedcontainers import SortedDict

class TimeMap:

    def __init__(self):
        self.timeMap = { }

    def set(self, key: str, value: str, timestamp: int) -> None:        
        if key in self.timeMap:
            self.timeMap[key][timestamp] = value 
        else:
            self.timeMap[key] = OrderedDict()
            self.timeMap[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.timeMap:
            return ""

        ts = list(self.timeMap[key].keys())
        print(ts)

        res = ""
        l = 0
        r = len(ts) - 1

        while l <= r:
            m =  (r + l) // 2

            if ts[m] <= timestamp:
                res = self.timeMap[key][ts[m]]
                l = m + 1
            else:
                r = m - 1
            
        return res
        





