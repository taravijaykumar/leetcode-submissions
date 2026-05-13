class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        ans = ""
        while columnNumber > 0:
            columnNumber -= 1
            ans += chr(columnNumber % 26 + ord ('A'))
            columnNumber = columnNumber // 26
        
        # print(ans)
        return ans[::-1]