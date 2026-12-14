class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        result = [0]*1001

        for i in trips:
            result[i[1]] += i[0]
            result[i[2]] -= i[0]

        for i in range(0,len(result)):
            if i>0:
                result[i] += result[i-1]
            if result[i] > capacity:
                return False
        return True
