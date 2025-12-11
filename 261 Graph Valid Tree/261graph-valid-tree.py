from typing import List

class Solution:
    def convert(self, n, edges):
        graph = {i: [] for i in range(n)}  # Initialize all nodes
        for e1, e2 in edges:
            graph[e1].append(e2)
            graph[e2].append(e1)
        return graph

    def has_cycle(self, graph, visited):
        stack = [(0, -1)]  # Stack stores (current_node, parent_node)
        while stack:
            node, parent = stack.pop()
            if node in visited:
                return True  # Cycle detected
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor != parent:  # Avoid revisiting the parent node
                    stack.append((neighbor, node))
        return False

    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:  # A valid tree must have exactly n-1 edges
            return False

        graph = self.convert(n, edges)
        visited = set()

        # Check for cycles
        if self.has_cycle(graph, visited):
            return False

        # Check if all nodes are connected
        return len(visited) == n