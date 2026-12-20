class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        def dfs(graph, node, visited):
            visited.add(node)
            stack = [node]
            res = []

            while stack:
                n = stack.pop()
                for nei in graph[n]:
                    if nei not in visited:
                        stack.append(nei)
                        visited.add(nei)
                res.append(n)
            return res
            
        graph = defaultdict(set)

        for account in accounts:
            for e in account[1:]:
                graph[account[1]].add(e)
                graph[e].add(account[1])
        
        visited = set()
        ans = []

        for account in accounts:
            name = account[0]
            for e in account[1:]:
                if e not in visited:
                    res = dfs(graph, e, visited)
                    ans.append([name]+sorted(res))
        return ans