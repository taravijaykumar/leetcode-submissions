class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        
        visited = set()
        q = collections.deque()
        
        visited.add(0)
        
        for key in rooms[0]:
            q.append(key)
            
        while q:
            key = q.popleft()
            visited.add(key)
            for k in rooms[key]:
                if k not in visited:
                    q.append(k)
        
        if len(visited) == len(rooms):
            return True
        return False