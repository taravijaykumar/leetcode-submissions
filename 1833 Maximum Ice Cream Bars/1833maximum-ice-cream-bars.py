class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        buckets = [0] * (max(costs)+1)

        for cost in costs:
            buckets[cost] += 1

        ice = 0

        for cost in range(1, max(costs)+1):
            if not buckets[cost]:
                continue
            
            if coins < cost:
                break
            
            count = min(buckets[cost], coins // cost)
            coins -= cost*count
            ice += count
        
        return ice
