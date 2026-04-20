class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        res = []
    
        wordDict = set(wordDict
        )
        def backtrack(start, path):
            if start == len(s):
                res.append(" ".join(path))
                return
            
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in wordDict:
                    path.append(word)
                    backtrack(end, path)
                    path.pop()

        
        backtrack(0,[])
        return res