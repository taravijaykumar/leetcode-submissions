class Solution:
    def longestStrChain(self, words: List[str]) -> int:
        dp = {}
        words = sorted(words, key=len)

        longest = 1

        for word in words:
            dp[word] = 1

            for i in range(len(word)):
                pred = word[:i] + word[i+1:]

                if pred in dp:
                    dp[word] = max(dp[pred] + 1, dp[word])
                    longest = max(longest, dp[word])

        return longest


        