class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        cars = sorted([(p,s) for p,s in zip(position,speed)],key=lambda x:x[0])
        st = []
        for car in cars[::-1]:
            time = (target - car[0])/car[1]

            if not st or time > st[-1]:
                st.append(time)

        return len(st) 