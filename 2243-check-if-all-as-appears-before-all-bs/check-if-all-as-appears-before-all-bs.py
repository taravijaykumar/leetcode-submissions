class Solution:
    def checkString(self, s: str) -> bool:
        b_seen = False
        for c in s:
            if c == 'a':
                if b_seen:
                    return False
            else:
                b_seen = True
        return True