class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        '''
        0, -1
        0, 1
        1, 0
        -1, 0
        
        '''
        m = len(image)
        n = len(image[0])
        
        visited = set()
        
        original_color = image[sr][sc]
        
        if image[sr][sc] == color:
            return image
        
        queue = collections.deque()
        queue.append((sr,sc))
        visited.add((sr,sc))
        
        while queue:
            r,c = queue.popleft()
            image[r][c] = color
            
            
            if r + 1 < m and (r+1,c) not in visited and image[r+1][c] == original_color:
                queue.append((r+1,c))
                visited.add((r+1,c))
            if r - 1 >= 0 and (r-1,c) not in visited and image[r-1][c] == original_color:
                queue.append((r-1,c))
                visited.add((r-1,c))
            if c + 1 < n and (r,c+1) not in visited and image[r][c+1] == original_color:
                queue.append((r,c+1))
                visited.add((r,c+1))
            if c - 1 >= 0 and (r,c-1) not in visited and image[r][c-1] == original_color:
                queue.append((r,c-1))
                visited.add((r,c-1))
        
        return image
            
            
        