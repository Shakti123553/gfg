class Solution:
    def factorial(self, n: int) -> int:
        def fac(n):
            if n==0:
                return 1
            else:
                return n*fac(n-1)
        return fac(n)
        
        
        