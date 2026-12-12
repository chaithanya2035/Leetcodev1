import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heapify_max(nums)
        for i in range(k-1):
            heappop_max(nums)

        return heappop_max(nums)
