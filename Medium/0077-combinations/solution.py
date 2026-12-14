class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []

        def fun(i,s):
            if len(s) == k:
                result.append(s)
                return 
            if i == n+1:
                return 
            fun(i+1,s+[i])
            fun(i+1,s)
        fun(1,[])

        return result
