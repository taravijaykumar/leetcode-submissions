class Solution:
    def maxTwoEvents(self, events: List[List[int]]) -> int:
        '''
        events.sort()
        n = len(events)
        
        def next_index(i):
            # find next event with start > events[i][1]
            j = i + 1
            while j < n and events[j][0] <= events[i][1]:
                j += 1
            return j
        
        def dfs(i, count):
            # base cases
            if i == n or count == 2:
                return 0
            
            # option 1: skip
            skip = dfs(i + 1, count)
            
            # option 2: take
            j = next_index(i)
            take = events[i][2] + dfs(j, count + 1)
            
            return max(skip, take)
        
        return dfs(0, 0)
        '''

        events.sort()
        n = len(events)
        memo = [[-1]*3 for _ in range(n)]

        starts = [event[0] for event in events ]
        
        def next_index(i):
            # find next event with start > events[i][1]
            '''
            j = i + 1
            while j < n and events[j][0] <= events[i][1]:
                j += 1
            return j
            '''
            j = bisect.bisect_right(starts, events[i][1])
            return j
        
        def dfs(i, count):
            # base cases
            if i >= n or count == 2:
                return 0
            
            if memo[i][count] != -1:
                return memo[i][count]
            
            # option 1: skip
            skip = dfs(i + 1, count)
            
            # option 2: take
            j = next_index(i)
            take = events[i][2] + dfs(j, count + 1)

            memo[i][count] = max(skip, take)
            return memo[i][count]            
        
        return dfs(0, 0)
