class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        intervals.append(newInterval)
        intervals.sort(key=lambda x:x[0])
        res = []
        c = 0
        for i in range(len(intervals)):
            if i == 0:
                res.append(intervals[i])
                c+=1
            else:
                if res[c-1][1] >= intervals[i][0]:
                    res[c-1][1] = max(res[c-1][1],intervals[i][1])
                else:
                    res.append(intervals[i])
                    c+=1

        return res
    
