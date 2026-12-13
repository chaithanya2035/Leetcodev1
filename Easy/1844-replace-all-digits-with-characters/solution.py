class Solution:
    def replaceDigits(self, s: str) -> str:
        result = ""
        for i in range(len(s)):
            if s[i].isalpha():
                result+=s[i]
            else:
                result += chr(ord(s[i-1])+int(s[i]))

        return result
