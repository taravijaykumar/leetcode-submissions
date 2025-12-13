class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = collections.defaultdict(list)
        for src, des in tickets:
            graph[src].append(des)
        
        for src in graph:
            graph[src].sort(reverse = True)

        print(graph)
        
        stack = ['JFK']
        res = []
        
        while stack:
            print(stack)
            while graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
                print("while", stack)
            res.append(stack.pop())
        
        return res[::-1]