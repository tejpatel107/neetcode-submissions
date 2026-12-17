class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        s1_dict = collections.Counter(s1)

        i = 0
        while i <= len(s2) - len(s1):

            if collections.Counter(s2[i:i+len(s1)]) == s1_dict:
                return True
            
            i += 1

        return False
