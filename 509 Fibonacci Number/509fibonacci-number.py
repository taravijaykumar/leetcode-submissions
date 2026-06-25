class Solution:
    def fib(self, n: int) -> int:
        if n < 2:
            return n
        
        curr = 0
        fn1 = 1
        fn0 = 0
        
        for i in range(2, n+1):
            curr = fn1 + fn0
            fn0 = fn1
            fn1 = curr

        # print(F)
        return curr