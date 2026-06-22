class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        counts = Counter(list(text))

        counts['l'] = counts['l'] // 2
        counts['o'] = counts['o'] // 2

        return min(counts['b'], counts['a'], counts['l'], counts['o'], counts['n'] )
         