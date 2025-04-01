class Solution:
    def groupStrings(self, strings: List[str]) -> List[List[str]]:
        '''
        Input: strings = ["abc","bcd","acef","xyz","az","ba","a","z"]

        Output: [["acef"],["a","z"],["abc","bcd","xyz"],["az","ba"]]
        
        2: (acef)
        1: (a z ...everything)
        2:
        3: 
        
        '''
        groups = collections.defaultdict(list)
        for s in strings:
            pattern = ()
            for i in range(1,len(s)):
                pattern = pattern + ((ord(s[i]) - ord(s[i-1]) + 26 ) % 26,)
            groups[ pattern ].append(s)
        return list(groups.values())
                    
                
        
        