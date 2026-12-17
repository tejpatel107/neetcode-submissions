class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        st = []

        def backtrack(s,op,cp):
            if op == cp == n:
                st.append(s)
                return
            if op < n:
                backtrack(s+"(",op+1,cp)
            if cp < op:
                backtrack(s+")",op,cp+1)

        backtrack("",0,0)
        return st
