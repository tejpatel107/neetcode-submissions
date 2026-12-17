class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        st = []
        for token in tokens:

            if token == "+":
                i = 0
                nums = []
                while st and i < 2:
                    nums.append(int(st.pop()))
                    i += 1
                st.append(sum(nums))
            elif token == "-":
                i = 0
                nums = []
                while st and i < 2:
                    nums.append(int(st.pop()))
                    i += 1
                st.append(nums[1] - nums[0])
            elif token == "*":
                i = 0
                nums = []
                while st and i < 2:
                    nums.append(int(st.pop()))
                    i += 1
                st.append(nums[0] * nums[1])
            elif token == "/":
                i = 0
                nums = []
                while st and i < 2:
                    nums.append(int(st.pop()))
                    i += 1
                st.append(nums[1] / nums[0])
            else: 
                st.append(token)

        return int(st[-1])
