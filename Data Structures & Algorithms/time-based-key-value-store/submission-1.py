from sortedcontainers import SortedDict

class TimeMap:

    def __init__(self):
        self.tMap = { }

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.tMap:
            self.tMap[key][timestamp] = value
        else:
            self.tMap[key] = { }
            self.tMap[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.tMap:
            return ""

        temp = list(self.tMap[key].keys())
        res = ""
        l = 0
        r = len(temp) - 1

        while l <= r:
            m = (l + r)//2
            if temp[m] <= timestamp:
                res = self.tMap[key][temp[m]]
                l = m + 1
            else:
                r = m - 1

        return res