class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        result = [0]*n
        for i in bookings:
            result[i[0]-1] += i[2]
            if i[1] < n:
                result[i[1]] -= i[2]

        for i in range(1,len(result)):
            result[i] += result[i-1]

        return result
