class Solution:
    def validPath(self, n: int, edges: List[List[int]], source: int, destination: int) -> bool:
        graph = collections.defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        def traverse(graph, source, dest, visited):
            if source in visited:
                return False
            if source == dest:
                return True
            
            visited.add(source)
            for neighbor in graph[source]:
                if traverse(graph, neighbor, dest, visited):
                    return True
            
            return False
        
        return traverse(graph, source, destination, set())
            
        