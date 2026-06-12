'''
class Solution:
    def assignEdgeWeights(self, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        mod = 1_000_000_007
        n = len(edges) + 1
        graph = [[] for _ in range(n + 1)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        def dfs(node: int, prev: int, target: int) -> int:
            if node == target:
                return 0

            for c in graph[node]:
                if c != prev:
                    dist = dfs(c, node, target)
                    if dist != -1:
                        return dist + 1
            
            return -1

        answer = []
        for node, target in queries:
            dist = dfs(node, 0, target)
            if dist == 0:
                answer.append(0)
            else:
                answer.append(pow(2, dist - 1, mod))
        
        return answer
'''
#  binary lifting LCA - TODO
class Solution:
    def assignEdgeWeights(self, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        MOD = 1_000_000_007

        n = len(edges) + 1

        graph = [[] for _ in range(n + 1)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        LOG = (n + 1).bit_length()

        depth = [0] * (n + 1)
        up = [[0] * (n + 1) for _ in range(LOG)]

        def dfs(v: int, p: int):
            up[0][v] = p

            for nxt in graph[v]:
                if nxt == p:
                    continue

                depth[nxt] = depth[v] + 1
                dfs(nxt, v)

        dfs(1, 0)

        for k in range(1, LOG):
            for v in range(1, n + 1):
                up[k][v] = up[k - 1][up[k - 1][v]]

        def lca(a: int, b: int) -> int:
            if depth[a] < depth[b]:
                a, b = b, a

            diff = depth[a] - depth[b]

            for k in range(LOG):
                if diff & (1 << k):
                    a = up[k][a]

            if a == b:
                return a

            for k in range(LOG - 1, -1, -1):
                if up[k][a] != up[k][b]:
                    a = up[k][a]
                    b = up[k][b]

            return up[0][a]

        ans = []

        for u, v in queries:
            w = lca(u, v)
            dist = depth[u] + depth[v] - 2 * depth[w]

            if dist == 0:
                ans.append(0)
            else:
                ans.append(pow(2, dist - 1, MOD))

        return ans
