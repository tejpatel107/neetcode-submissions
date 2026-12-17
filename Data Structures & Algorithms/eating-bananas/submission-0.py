class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        res = -1

        l, r = 1, max(piles)

        while l <= r:
            m = (l + r) // 2

            th, inRange = 0, True
            for pile in piles:
                th += math.ceil(float(pile/m))
                if th > h:
                    inRange = False
                    break

            if inRange:
                res = m
                r = m - 1
            else:
                l = m + 1


        return res