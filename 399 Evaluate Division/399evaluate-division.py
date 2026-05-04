class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(dict)

        for i in range(len(values)):
            graph[equations[i][0]][equations[i][1]] = values[i]
            graph[equations[i][1]][equations[i][0]] = 1/values[i]
        
        print(graph)

        res = []

        for q1, q2 in queries:
            # print(q1, q2)
            if q1 not in graph or q2 not in graph:
                res.append(-1.0)
                continue
            if q1 == q2:
                res.append(1.0)
                continue
            
            
            stack = [(q1, 1)]
            seen = set([q1])
            found = False

            while stack:
                node, div = stack.pop()
                if node == q2:
                    res.append(div)
                    found = True
                    break
                for neighbor, value in graph[node].items():
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append((neighbor, div*value))
            if not found:
                res.append(-1.0)
                
        return res
                    