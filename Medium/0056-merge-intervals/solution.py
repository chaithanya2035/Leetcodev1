class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        res = []
        intervals.sort()
        res.append(intervals[0])
        k = 0

        for i in range(len(intervals)):
            if res[k][1] >= intervals[i][0]:
                res[k][1] = max(res[k][1],intervals[i][1])
            else:
                res.append(intervals[i])
                k+=1

        return res
