class Solution:
    def myAtoi(self, s: str) -> int:
        num=0
        neg=1
        s=s.strip()
        for i in range(len(s)):
            if i==0 and s[i]=='-':
                neg=-1
            elif i==0 and s[i]=='+':
                continue
            elif s[i].isdigit():
                num=num*10+int(s[i])
            else:
                break
        num*=neg
        num=max(-2**31,min(2**31-1,num))
        return num
        
            

        
