from collections import Counter as ct
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        frq = ct(bulbs)
        res = []
        for i in frq:
            if frq[i]%2 == 1:
                res.append(i)

        return sorted(res)
