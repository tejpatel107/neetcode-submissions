class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        st = []
        for token in tokens:

            if token == "+":
                st.append(int(st.pop()) + int(st.pop()))
            elif token == "-":
                a, b = int(st.pop()), int(st.pop())
                st.append(b - a)
            elif token == "*":
                st.append(int(st.pop()) * int(st.pop()))            
            elif token == "/":
                a,b = int(st.pop()), int(st.pop())
                st.append(b/a)
            else: 
                st.append(token)

        return int(st[-1])
