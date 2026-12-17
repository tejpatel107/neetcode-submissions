class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        temp = temperatures
        res = [0] * len(temp)
        st = []

        for i in range(len(temp)):

            while st and temp[st[-1]] < temp[i]:
                idx = st.pop()
                res[idx] = i - idx
            
            st.append(i)

        return res