class Solution:
    def isValid(self, s: str) -> bool:
        
        st = []

        for c in s:

            if not st or c == "(" or c == "[" or c == "{":
                st.append(c)
            elif ((c == ")" and st[-1] == "(") or
                (c == "]" and st[-1] == "[") or
                (c == "}" and st[-1] == "{")) :
                st.pop()
            else:
                st.append(c)
            
        return True if not st else False