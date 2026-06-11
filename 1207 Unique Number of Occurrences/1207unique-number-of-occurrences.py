class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        counts = Counter(arr)

        seen = set()

        for num, count in counts.items():
            if count in seen:
                return False
            seen.add(count)
        
        return True