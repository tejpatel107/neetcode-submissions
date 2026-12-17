class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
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
        while queue:
            
            for i in range(len(queue)):
                req = queue.popleft()
                count += 1
                for src in graph[req]:
                    inDegrees[src] -= 1
                    if inDegrees[src] == 0:
                        queue.append(src)
                # source += 1

        return count == numCourses
