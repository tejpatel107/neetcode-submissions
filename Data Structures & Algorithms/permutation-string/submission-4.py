class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        s1_dict = collections.Counter(s1)

        for r in range(len(s2)-len(s1)+1):
            
            count = collections.Counter(s2[r:len(s1)+r])
            if count == s1_dict:
                return True

        return False