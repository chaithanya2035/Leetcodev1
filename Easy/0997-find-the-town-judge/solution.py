class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        seen = set()
        trusted = [0]*(n+1)

        for i in trust:
            seen.add(i[0])
            trusted[i[1]] += 1

        for i in range(n):
            if (i+1) not in seen and trusted[i+1] == (n-1):
                return i+1

        return -1
