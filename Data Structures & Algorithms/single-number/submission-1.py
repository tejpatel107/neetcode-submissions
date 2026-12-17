class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        seen = set()
        repeated = set()

        for num in nums:
            if num in seen:
                repeated.add(num)            
            seen.add(num)

        return list(seen-repeated)[0]