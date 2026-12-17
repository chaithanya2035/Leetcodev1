class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        seen = set()
        out = set()
        for i,j in paths:
            seen.add(i)
            seen.add(j)
            out.add(i)

        for v in seen:
            if v not in out:
                return v
