class Solution:
    def intToRoman(self, num: int) -> str:
        digits = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ]
        # print(digits)

        ans = ""

        while num:
            # print(num)
            largest = -1
            for n, rep in digits:
                if n <= num:
                    largest = n
                    break
            ans += rep
            num = num - largest
            # print(ans)
        
        return ans
                
            


        
        return ans