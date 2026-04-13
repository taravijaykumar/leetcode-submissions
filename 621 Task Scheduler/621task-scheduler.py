class Solution:

    def leastInterval(self, tasks, n):
        freq = Counter(tasks)
        maxHeap = [-f for f in freq.values()]
        heapq.heapify(maxHeap) #pq

        time = 0
        q = deque()  # (ready_time, count) cooldown

        while maxHeap or q:
            time += 1

            if maxHeap:
                count = heapq.heappop(maxHeap) + 1
                if count != 0:
                    q.append((time + n, count))

            if q and q[0][0] == time:
                heapq.heappush(maxHeap, q.popleft()[1])

        return time