from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_counts = Counter(magazine)
        note_counts = Counter(ransomNote)

        for c in ransomNote:
            if note_counts.get(c) > magazine_counts.get(c, 0):
                return False

        return True        