from heapq import heappush, heappop, heapify

class Solution:
    def assignTasks(self, servers: list[int], tasks: list[int]) -> list[int]:
        ans = []
        t = 0

        servers_avail = [
            (weight, i) for i, weight in enumerate(servers)
        ]
        heapify(servers_avail)

        servers_unavail = []

        for i, duration in enumerate(tasks):

            # Task i arrives at time i
            t = max(t, i)

            # If all servers are busy, jump to earliest finish time
            if not servers_avail:
                t = max(t, servers_unavail[0][0])

            # Release ALL servers that have finished
            while servers_unavail and servers_unavail[0][0] <= t:
                finish, sw, si = heappop(servers_unavail)
                heappush(servers_avail, (sw, si))

            # Assign current task
            sw, si = heappop(servers_avail)
            heappush(servers_unavail, (t + duration, sw, si))

            ans.append(si)

        return ans