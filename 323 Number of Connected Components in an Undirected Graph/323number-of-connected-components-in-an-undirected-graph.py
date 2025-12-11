class Solution:
    def convert(self, n, edges):
        graph = {i: [] for i in range(n)}
        for e1, e2 in edges:
            graph[e1].append(e2)
            graph[e2].append(e1)
        return graph
            
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = self.convert(n, edges)
        
        def traverse(graph, node, visited):
            if node in visited:
                return False
            
            visited.add(node)
            for neighbor in graph[node]:
                traverse(graph, neighbor, visited)
            
            return True
        
        count = 0
        visited = set()
        
        for node in graph:
            if traverse(graph, node, visited):
                count += 1
        return count
        