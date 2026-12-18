class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        in_d = [0]*n
        ans = []
        for u,v in edges:
            in_d[v] += 1

        for i in range(n):
            if in_d[i] == 0:
                ans.append(i)

        return ans
