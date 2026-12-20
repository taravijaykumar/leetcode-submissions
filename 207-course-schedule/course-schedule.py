class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #  3 : 0,1,2.     0,1 0,2 1,2
        #  []
        if not prerequisites:
            return True
        
        indegree = [0] * numCourses
        graph = defaultdict(list)

        for c1, c2, in prerequisites:
            indegree[c1] += 1
            graph[c2].append(c1)

        queue = deque()
        total = 0

        for i, cnt in enumerate(indegree):
            if cnt == 0:
                queue.append(i)
        
        if not queue:
            return False        

        while queue:
            c = queue.popleft()
            total += 1

            for nc in graph[c]:
                indegree[nc] -= 1

                if indegree[nc] == 0:
                    queue.append(nc)
        
        return total == numCourses
                


        