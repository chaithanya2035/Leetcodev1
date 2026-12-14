class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        def comb(s):
            if len(s) == len(nums):
                result.append(s)
                return 
            for i in range(len(nums)):
                if nums[i] not in s:
                    comb(s+[nums[i]])

        comb([])
        return result
