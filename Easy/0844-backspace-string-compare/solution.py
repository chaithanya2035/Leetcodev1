class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        l1 = list(s)
        l2 = list(t)

        for l in [l1,l2]:
            i = 0
            while i < len(l):
                if l[i] == "#":
                    l.pop(i)
                    if i>0:
                        l.pop(i-1)
                        i-=1
                else:
                    i+=1

        return l1 == l2 
