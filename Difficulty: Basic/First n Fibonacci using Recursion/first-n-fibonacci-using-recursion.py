class Solution:
    def fibonacciNumbers(self, n: int) -> list[int]:

        def fib(num):
            if num == 0:
                return 0
            if num == 1:
                return 1

            return fib(num-1) + fib(num-2)

        result = []

        for i in range(n):
            result.append(fib(i))

        return result