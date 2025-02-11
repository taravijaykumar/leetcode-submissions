from collections import Counter
class Solution:
    def reorganizeString(self, s: str) -> str:
        #  {a:4, b"3, c:2, d:2}

        solution = []

        pq = [(-count, char) for char, count in Counter(s).items()]
        heapify(pq)
        print(pq)

        while pq:
            count1, char1 = heappop(pq)
            if not solution or solution[-1] != char1:
                solution.append(char1)
                if count1+1 !=0:
                    heappush(pq, (count1+1, char1))
            else:
                if not pq:
                    return ''
                count2, char2 = heappop(pq)
                solution.append(char2)
                if count2+1 !=0:
                    heappush(pq, (count2+1, char2))
                heappush(pq, (count1, char1))
        
        return ''.join(solution)



        