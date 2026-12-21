class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        d = {i:0 for i in range(numCourses)}

        for u,v in prerequisites:
            d[u] += 1

        q = []
        for i in d:
            if d[i] == 0:
                q.append(i)

        # print(q,d)
        res = []
        while q:
            data = q.pop(0)
            res.append(data)
            for u,v in prerequisites:
                if v == data:
                    d[u] -= 1
                    if d[u] == 0:
                        q.append(u)

        if len(res) == numCourses:
            return True
        return False

        
