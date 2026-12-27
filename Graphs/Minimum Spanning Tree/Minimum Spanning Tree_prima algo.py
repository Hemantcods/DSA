import heapq
class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        que=[]
        total=0
        # wt,node
        heapq.heappush(que,(0,0))
        inMST=[False]*len(adj)
        while que:
            wt,node=heapq.heappop(que)
            if inMST[node]:
                continue
            inMST[node]=True
            total+=wt
            for v,w in adj[node]:
                if inMST[v]==False:
                    heapq.heappush(que,(w,v))
        return total
            