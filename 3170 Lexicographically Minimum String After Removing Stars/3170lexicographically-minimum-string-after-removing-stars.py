class Solution:
    def clearStars(self, s: str) -> str:
        '''
        aa*bbb*css**a
        bcssa

        '''
        heap = []
        heapq.heappush(heap, (ord(s[0]), 0))
        idxs = set()

        for i in range(1, len(s)):
            if s[i] != "*":
                heapq.heappush(heap, (ord(s[i]), -i))
            else:
                idxs.add(i)
                idx = -heapq.heappop(heap)[1]
                idxs.add(idx)
        
        return "".join(
            c for i, c in enumerate(s) if i not in idxs
        )
