def buildadj(edges): 
        adj=defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        return adj
def findDiameter(adj):
    farthestNode,dist=BFS(adj,0)
    otherNode,diameter=BFS(adj,farthestNode)
    print(otherNode)
    return diameter
def BFS(adj,src):
    q=deque()
    visited=defaultdict(bool)
    q.append(src)
    farthest=src
    dis=0
    visited[src]=True
    while q:
        process=len(q)
        for count in range(process):
            cur=q.popleft()
            farthest=cur
            for v in adj[cur]:
                if not visited[v]:
                    visited[v]=True
                    q.append(v)
        if q:
            dis+=1
    return farthest,dis
class Solution:
    def minimumDiameterAfterMerge(self, edges1: List[List[int]], edges2: List[List[int]]) -> int:
        # find diameter of both and take the half of them and add at end 
        # ans=max(d1,d2,combined)
        adj1=buildadj(edges1)
        adj2=buildadj(edges2)
        d1=findDiameter(adj1)
        d2=findDiameter(adj2)
        combined=(d1+1)//2 + (d2+1)//2 +1
        return max(d1,d2,combined)