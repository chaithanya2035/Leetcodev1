class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        f = [0]*(max(nums)+1)
        for i in nums:
            f[i]+=1


        u = 0
        for i in range(len(f)):
            while f[i]!=0:
                nums[u] = i
                f[i] -= 1
                u+=1

        

