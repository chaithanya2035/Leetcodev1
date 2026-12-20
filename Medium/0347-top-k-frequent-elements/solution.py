class Solution(object):
    def topKFrequent(self, nums, k):
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        l = []
        for key, value in freq.items():
            l.append((value, key))

        l.sort(reverse=True)

        ans = []
        for i in range(k):
            ans.append(l[i][1])

        return ans
