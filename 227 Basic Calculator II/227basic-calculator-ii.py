class Solution:
    def calculate(self, s: str) -> int:
        num = 0
        prev_operator = '+'
        result = 0
        prev_num = 0
        
        for i in range(len(s) + 1):
            ch = s[i] if i < len(s) else '+'
            
            if ch.isdigit():
                num = num * 10 + int(ch)
            
            if not ch.isdigit() and ch != ' ' or i == len(s):
                if prev_operator == '+':
                    result += prev_num
                    prev_num = num
                if prev_operator == '-':
                    result += prev_num
                    prev_num = -num
                if prev_operator == '*':
                    prev_num = prev_num * num
                if prev_operator == '/':
                    prev_num = int(prev_num / num)
                
                prev_operator = ch
                num = 0

        result += prev_num
        return result