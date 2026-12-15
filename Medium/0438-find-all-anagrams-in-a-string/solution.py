class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        k = len(p)
        s1 = sorted(p)
        result = []

        for i in range(len(s)-k+1):
            if sorted(s[i:i+k]) == s1:
                result.append(i)

        return result
