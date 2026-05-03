class Solution:
    def removeInvalidParentheses(self, s: str):
        level = {s}
        
        while True:
            valid = [x for x in level if self.isValid(x)]
            print(level, valid)
            if valid:
                return valid
            
            next_level = set()
            for item in level:
                for i in range(len(item)):
                    # only remove parentheses
                    if item[i] not in '()':
                        continue
                    next_level.add(item[:i] + item[i+1:])
            
            level = next_level

    def isValid(self, s):
        count = 0
        for c in s:
            if c == '(':
                count += 1
            elif c == ')':
                count -= 1
                if count < 0:
                    return False
        return count == 0