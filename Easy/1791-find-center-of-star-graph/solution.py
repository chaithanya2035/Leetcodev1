class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d = {}
        for u ,v in edges:
            d[u] = d.get(u,0)+1
            d[v] = d.get(v,0)+1
        for i in d:
            if d[i]==len(edges):
                return i
        return -1 
        


