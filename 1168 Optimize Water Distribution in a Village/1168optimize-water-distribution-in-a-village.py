class Solution:
    def minCostToSupplyWater(self, n: int, wells: List[int], pipes: List[List[int]]) -> int:
        # Step 1: Build the graph
        graph = defaultdict(list)
        
        # Add virtual node (node 0) edges for wells
        for i in range(n):
            graph[0].append((wells[i], i + 1))  # (cost, house)
        
        # Add edges for pipes
        for house1, house2, cost in pipes:
            graph[house1].append((cost, house2))
            graph[house2].append((cost, house1))
        
        # Step 2: Prim's Algorithm
        min_heap = [(0, 0)]  # (cost, house), start with the virtual node (0)
        visited = set()
        total_cost = 0
        
        while len(visited) < n + 1:  # We need to visit all houses (including the virtual node)
            cost, house = heappop(min_heap)
            
            if house in visited:
                continue
            
            # Add the house to the MST
            visited.add(house)
            total_cost += cost
            
            # Add all edges from this house to the heap
            for edge_cost, neighbor in graph[house]:
                if neighbor not in visited:
                    heappush(min_heap, (edge_cost, neighbor))
        
        return total_cost