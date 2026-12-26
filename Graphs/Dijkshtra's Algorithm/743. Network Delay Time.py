class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj=defaultdict(list)
        for u,v,w in times:
            adj[u].append([v,w])
        res=[float('inf')]*(n+1)
        queue=[]
        res[k]=0
        heapq.heappush(queue,[0,k])
        while queue:
            d,node=heapq.heappop(queue)
            for v,wt in adj[node]:
                if d+wt<res[v]:
                    res[v]=d+wt
                    heapq.heappush(queue,[d+wt,v])
        ans=0
        for i in range(1,n+1):
            ans=max(res[i],ans)
        return -1 if ans==float('inf') else ans
