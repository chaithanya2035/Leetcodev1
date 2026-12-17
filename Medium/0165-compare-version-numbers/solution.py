class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        l1=[]
        for x in [version1,version2]:
            l=[]
            j=0
            for i in range(len(x)):
                if x[i]=='.':
                    l.append(int(x[j:i]))
                    j=i+1
            if j<len(x):
                l.append(int(x[j:]))       
            l1.append(l)
        a=l1[0]
        b=l1[1]
        n=max(len(a),len(b))
        for i in range(n):
            x=a[i] if i<len(a) else 0
            y=b[i] if i<len(b) else 0
            if x>y:
                return 1
            if x<y:
                return -1
        return 0
