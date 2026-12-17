class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        # create the adj list (graph) and fill the inDegree
        graph = {i : [] for i in range(numCourses)}
        inDegrees = [0] * numCourses
        for src, req in prerequisites:
            graph[req].append(src)
            inDegrees[src] += 1

        # bfs code
        queue = deque([])
        for i in range(numCourses): 
            if inDegrees[i] == 0:
                queue.append(i)

        count = 0
        res = []
        while queue:
            
            for i in range(len(queue)):
                req = queue.popleft()
                count += 1
                for src in graph[req]:
                    inDegrees[src] -= 1
                    if inDegrees[src] == 0:
                        queue.append(src)
                res.append(req)

        if not (count == numCourses):
            return []

        return res
