class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0
        sign = 1
        ans = 0
        for i in range(len(s)):
            if s[i].isdigit():
                num = num*10+int(s[i])
            elif s[i] in ['+','-']:
                ans += sign*num
                num = 0
                sign = 1 if s[i] == '+' else -1
            elif s[i] == "(":
                stack.append(ans)
                stack.append(sign)
                ans = 0
                sign = 1
            elif s[i] == ")":
                ans += sign*num
                num = 0
                ans = ans*stack.pop()+stack.pop()

        return ans+sign*num              
