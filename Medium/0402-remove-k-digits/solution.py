class Solution:
    def removeKdigits(self,num: str, k: int) -> str:
        stack = []
        lis = list(num)
        for i in range(len(lis)):
            while stack and stack[-1] > lis[i] and k != 0:
                stack.pop()
                k-=1
            stack.append(lis[i])

        while k > 0:
            stack.pop()
            k -= 1

        res = "".join(stack).lstrip('0')
        return res if res else "0"

            
        

        

