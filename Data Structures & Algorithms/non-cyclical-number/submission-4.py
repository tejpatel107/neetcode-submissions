class Solution:
    def isHappy(self, n: int) -> bool:
        
        def sumOfSquares(num):

            total = 0 

            while num:

                total += pow(num % 10, 2)
                num = num // 10
            
            return total

        fast = sumOfSquares(n)
        slow = n

        while slow != fast:
            fast = sumOfSquares(fast)
            fast = sumOfSquares(fast)
            slow = sumOfSquares(slow)

        return True if fast == 1 else False