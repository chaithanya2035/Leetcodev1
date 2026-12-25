class Solution:
    def decodeString(self, s: str) -> str:
        s1 = ""
        num = 0
        stack1 = []
        stack2 = []

        for i in range(len(s)):
            if s[i].isdigit():
                num = num*10+int(s[i])
            elif s[i] == "[":
                stack1.append(num)
                stack2.append(s1)
                num = 0
                s1 = ""
            elif s[i] == "]":
                s1 = stack2.pop()+s1*stack1.pop()
            else:
                s1 += s[i]
        return s1
        
