class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        def has_all(s):
            return all(v > 0 for k,v in s.items())

        left = right = total = 0
        counts = {'a': 0, 'b':0, 'c':0}

        while right < len(s):
            counts[s[right]] += 1

            while has_all(counts):
                total += len(s) - right
                counts[s[left]] -= 1
                left += 1
            
            # print(counts)
            # print(total)
            
            right += 1
        
        return total


            
            
