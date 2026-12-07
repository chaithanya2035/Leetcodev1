class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nums[:] = nums[::-1]
        k = k%len(nums)
        
        def rotate(s,e,nums):
            while s < e:
                nums[s] = nums[s]^nums[e]
                nums[e] = nums[s]^nums[e]
                nums[s] = nums[s]^nums[e]
                s+=1
                e-=1

        rotate(0,k-1,nums)
        rotate(k,len(nums)-1,nums)
        
