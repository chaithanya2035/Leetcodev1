class Solution:
    def longestPrefix(self, s: str) -> str:
        f=""
        for i in range(1,len(s)):
            if s[:i]==s[len(s)-i:]:
                f=s[:i]
        return f 
