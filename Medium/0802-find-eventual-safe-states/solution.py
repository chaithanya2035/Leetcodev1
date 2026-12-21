class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        d={u:0 for u in range(len(graph))} 
        rev={u:[] for u in range(len(graph))}  
        for u in range(len(graph)): 
            for v in graph[u]:  
                d[u]+=1   
                rev[v].append(u)
        q=[]
        for i in d:
            if d[i]==0:
                q.append(i)
        ans=[]
        while q:
            data=q.pop(0) 
            ans.append(data)
            for i in rev[data]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        return sorted(ans)
