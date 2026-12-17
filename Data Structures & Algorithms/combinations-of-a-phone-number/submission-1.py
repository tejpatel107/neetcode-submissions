class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if len(digits) == 0:
            return []

        digitsToChar = {
            # 1 : [""],
            2 : ["a","b","c"],
            3 : ["d","e","f"],
            4 : ["g","h","i"],
            5 : ["j","k","l"],
            6 : ["m","n","o"],
            7 : ["p","q","r","s"],
            8 : ["t","u","v"],
            9 : ["w","x","y","z"]
        }

        res = []

        def bt(idx, comb):
            
            if idx == len(digits):
                res.append(comb)
                return 
            
            for char in digitsToChar[int(digits[idx])]:
                
                comb += char
                bt(idx+1,comb)
                comb = comb[:len(comb)-1]

        bt(0,"")
        return res













