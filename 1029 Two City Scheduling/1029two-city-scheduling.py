class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        '''

        '''
        costs.sort(key=lambda x: x[0] - x[1])
        print(costs)

        total = 0
        for costA, costB in costs[:len(costs)//2]:
            total += costA
        
        for costA, costB in costs[len(costs)//2:]:
            total += costB

        return total