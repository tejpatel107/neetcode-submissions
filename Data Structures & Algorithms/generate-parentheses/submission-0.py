class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        st = []
        def backtrack(op, cp):
            if op == cp == n:
                res.append("".join(st))
                return 

            if op < n:
                st.append("(")
                backtrack(op+1,cp)
                st.pop()
            
            if cp < op:
                st.append(")")
                backtrack(op,cp+1)
                st.pop()
            
        backtrack(0,0)
        return res