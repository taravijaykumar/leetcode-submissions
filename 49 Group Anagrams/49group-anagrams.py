from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        
        for word in strs:
            chrs = [0] * 26
            for c in word:
                chrs[ord(c) - ord('a')] += 1
            
            groups[tuple(chrs)].append(word)
        
        return list(groups.values())

        