from collections import Counter as ct
class Solution:
    def frequencySort(self, s: str) -> str:
        frq = ct(s)
        frq = dict(sorted(frq.items(),key=lambda x:x[1],reverse = True))
        result = ""
        for i in frq:
            result+=i*frq[i]

        return result
