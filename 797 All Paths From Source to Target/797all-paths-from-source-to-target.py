class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        res = []

        adjlist = {}

        for i, nei in enumerate(graph):
            adjlist[i] = nei

        n = len(adjlist)


        def backtrack(node, path):
            nonlocal res, n

            if node == n - 1:
                res.append(path[:])
                return

            for neighbor in adjlist[node]:
                path.append(neighbor)
                # print("1:", node, neighbor, path)
                backtrack(neighbor, path)
                # print("2:", node, neighbor, path)
                path.pop()
        
        backtrack(0, [0])
        return res