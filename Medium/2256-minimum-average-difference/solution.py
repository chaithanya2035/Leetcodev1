class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        p = 0
        s = sum(nums)
        n = len(nums)
        u = []
        for i in range(n):
            p += nums[i]
            s -= nums[i]
            avg_p = p//(i+1)
            avg_s = s//(n-i-1) if i != n-1 else 0
            u.append(abs(avg_p-avg_s))

        return u.index(min(u))
