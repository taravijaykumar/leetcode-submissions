class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            "(" : ")",
            "[" : "]",
            "{" : "}",
            ")" : "(",
            "]" : "[",
            "}" : "{",   
        }
        
        opens = ["{", "(", "["]
        closes = ["}", ")", "}"]
        
        for bracket in s:
            if bracket in opens: #open
                stack.append(bracket)
            else: #close
                if not stack:
                    return False
                popped = stack.pop()
                if pairs[bracket] != popped:
                    return False
        if stack:
            return False
    
        return True
        