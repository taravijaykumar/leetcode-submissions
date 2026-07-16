class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return abs(a)

        sum_odd = sum_even = 0
        for i in range(1, 2*n+1, 2):
            sum_odd += i
        for i in range(2, 2*n+1, 2):
            sum_even += i
        # print(n, sum_odd, sum_even)
        
        return gcd(sum_odd, sum_even)
