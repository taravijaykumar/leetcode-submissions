
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {x: [] for x in range(numCourses)}
        indegree = [0] * numCourses

        for A, B in prerequisites:
            graph[B].append(A)
            indegree[A] += 1

        res = []
        queue = deque()

        # start with all nodes having indegree 0
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        while queue:
            node = queue.popleft()
            res.append(node)

            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return res if len(res) == numCourses else []