class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        if digits[-1] != 9:
            digits[-1] += 1
            return digits
        else:
            i = len(digits) - 2
            while i >= 0:
                if digits[i] != 9:
                    break
                i -= 1            
                
            if i >= 0:
                digits[i] += 1
                
                for j in range(i+1,len(digits)):
                    digits[j] = 0
                
                return digits
            else:
                digits = [0] * (len(digits)+1)
                digits[0] = 1
                return digits 