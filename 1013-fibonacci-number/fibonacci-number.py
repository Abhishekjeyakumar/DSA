class Solution:
    def fib(self, n: int) -> int:
        aj = {}
        def recursive(n):
            if n<=1:
                return n
            if n in aj:
                return aj[n]
            aj[n] = recursive(n-1)+recursive(n-2)
            return aj[n]
        return recursive(n)