class Solution:
    def countBits(self, n: int) -> List[int]:
        
        res = [0] * (n+1)
        for i in range(1,n+1):
            res[i] = self.hammingWeight(i)

        return res

    def hammingWeight(self, n: int) -> int:
        
        count = 0
        while n:
            n = n & (n-1)
            count += 1

        return count         