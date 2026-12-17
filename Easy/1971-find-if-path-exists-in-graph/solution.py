class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        d = {}
        for i in edges:
            d.setdefault(i[0], []).append(i[1])
            d.setdefault(i[1], []).append(i[0])
        seen = set()
        stack = [source]
        while stack:
            curr = stack.pop()
            if curr == destination:
                return True
            if curr not in seen:
                seen.add(curr)
                for j in d.get(curr, []):
                    if j not in seen:
                        stack.append(j)
        return False
