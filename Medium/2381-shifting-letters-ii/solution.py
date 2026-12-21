class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        lis = [0]*(len(s)+1)

        for i in range(len(shifts)):
            start = shifts[i][0]
            end = shifts[i][1]
            d = shifts[i][2]

            if d == 0:
                d = -1

            lis[start] += d
            lis[end+1] -= d

        for i in range(1,len(lis)):
            lis[i] += lis[i-1]
        ans = []
        for i in range(len(s)):
            ans.append(chr((ord(s[i])-97+lis[i])%26+97))

        return "".join(ans)
        
