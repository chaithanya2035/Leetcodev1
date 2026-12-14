class Solution:
    def binaryString(self,n,a,result):
        if len(result)==n:
            a.append(result)
            return
        if len(result) == 0 or (len(result)>0 and result[-1]!="0"):
            self.binaryString(n,a,result+"0")
        self.binaryString(n,a,result+"1")
        
    def validStrings(self, n: int) -> List[str]:
        result = []
        self.binaryString(n,result,"")
        return result
