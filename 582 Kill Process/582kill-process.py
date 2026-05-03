class Solution:
    def killProcess(self, pid: List[int], ppid: List[int], kill: int) -> List[int]:
        res = []
        child = defaultdict(list)

        for i in range(len(pid)):
            child[ppid[i]].append(pid[i])
        
        queue = deque([kill])

        while queue:
            p = queue.popleft()
            res.append(p)
            queue.extend(child[p])
        return res