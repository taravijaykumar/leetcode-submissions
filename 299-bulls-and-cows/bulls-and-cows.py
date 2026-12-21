class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = cows = 0
        s = Counter(secret)

        for i in range(len(secret)):
            if secret[i] == guess[i]:
                bulls += 1
                s[secret[i]] -= 1
        
        for i in range(len(guess)):
            if guess[i] in s and secret[i] != guess[i] and s[guess[i]] > 0:
                cows += 1
                s[guess[i]] -= 1
        
        return f"{bulls}A{cows}B"

