class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        max_sum = 0
        min_sum = 0

        run_max = 0
        run_min = 0

        for i in nums:
            run_max = max(i,run_max+i)
            run_min = min(i,run_min+i)

            max_sum = max(max_sum,run_max)
            min_sum = min(min_sum,run_min)

        return max(max_sum,abs(min_sum))
