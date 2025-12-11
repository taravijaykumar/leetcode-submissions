class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        def traverse(isConnected, node, seen):
            seen.add(node)
            
            for i in range(len(isConnected)):
                if isConnected[node][i] == 1 and i not in seen:
                    traverse(isConnected, i, seen)
        
        count = 0
        seen = set()
        
        for i in range(len(isConnected)):
            if i not in seen:
                count +=1
                traverse(isConnected, i, seen)
        
        return count
    
