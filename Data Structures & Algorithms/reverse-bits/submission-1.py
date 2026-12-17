class Solution:
    def reverseBits(self, n: int) -> int:
        
        shift = 31
        lsb = 1
        res = 0

        while n:

            temp = n & lsb
            res = (temp << shift) | res
            # res = res | temp
            shift -= 1
            n = n >> 1

        return res
