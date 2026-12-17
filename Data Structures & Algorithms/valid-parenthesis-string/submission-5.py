class Solution:
    def checkValidString(self, s: str) -> bool:
        
        stack = []
        stars = []

        for i in range(len(s)):

            if s[i] == "(":
                stack.append(i)
            elif s[i] == "*":
                stars.append(i)
            else:
                if stack:
                    stack.pop()
                elif stars:
                    stars.pop()
                else:
                    return False
            
        while stack and stars and stack[-1] < stars[-1]:
            stack.pop()
            stars.pop()

        print(stack)
        return True if not stack else False

            
