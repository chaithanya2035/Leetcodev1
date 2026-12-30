from collections import Counter as ct
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        frq = ct(arr)

        for i in frq:
            if frq[i] == 1:
                k -= 1
                if k == 0:
                    return i

        return ""
