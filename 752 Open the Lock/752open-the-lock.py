class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        '''
        q = [0000]
        nexts = +0001, +0010, +0100, +1000
        add nexts to q if not a deadend
        visited = []
        steps +=1
        if next == target:
            return steps
        else return -1 at end
        '''
        def next_num(n: str):
            return str(int(n) + 1) if n != "9" else "0"
        def prev_num(n: str):
            return str(int(n) - 1) if n != "0" else "9"
        
        q = collections.deque()
        steps = 0
        visited = set(deadends)
        
        q.append("0000")

        if "0000" in deadends:
            return -1
        
    
        while q:
            for _ in range(len(q)):
                num = q.popleft()
                
                if num == target:
                    return steps
                
                
                visited.add(num)
                
                nexts = [next_num(num[0])+num[1:], num[0]+next_num(num[1])+num[2:],
                        num[0:2]+next_num(num[2])+num[3], num[0:3]+next_num(num[3])]

                prevs = [prev_num(num[0])+num[1:], num[0]+prev_num(num[1])+num[2:],
                        num[0:2]+prev_num(num[2])+num[3], num[0:3]+prev_num(num[3])]
                
                for neighbor in nexts:
                    if neighbor not in visited:
                        q.append(neighbor)
                        visited.add(neighbor)
                
                for neighbor in prevs:
                    if neighbor not in visited:
                        q.append(neighbor)
                        visited.add(neighbor)

            steps += 1
            
        return -1
            
            
            