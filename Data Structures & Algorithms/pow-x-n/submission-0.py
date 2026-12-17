class Solution:
    def myPow(self, x: float, n: int) -> float:
        

        def solve(num: float, n):

            if n == 0:
                return 1

            if n < 0:
                return solve(1/num, -n)
            
            if n % 2 == 0:
                return solve(num * num, n / 2)
            else:
                return num*solve(num * num, (n - 1) / 2)

        return solve(x, n)