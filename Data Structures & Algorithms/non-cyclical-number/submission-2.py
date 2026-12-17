class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()

        while n not in seen:

            seen.add(n)

            curr = 0
            while n:

                curr += pow((n % 10),2)
                n = n // 10

            n = curr
            print(n)
            if n == 1:
                return True

        return False