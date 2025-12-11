class Solution:
    def earliestAcq(self, logs: List[List[int]], n: int) -> int:
        logs = sorted(logs, key=lambda x: x[0])
        
        graph = {i:[] for i in range(n)}
        
        
        def is_fully_connected():
            visited = set()
            queue = deque([0])
            while queue:
                node = queue.popleft()
                visited.add(node)
                for neighbor in graph[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
            
            
            return len(visited) == n
        
        for timestamp, p1, p2 in logs:
            graph[p1].append(p2)
            graph[p2].append(p1)
            
            if is_fully_connected():
                return timestamp
            
        
        
        return -1