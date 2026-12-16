class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited=[False]*n
        adj=defaultdict(list)
        for i in range(n):
            for j in range(n):
                if isConnected[i][j]:
                    adj[i].append(j)
                    adj[j].append(i)
        ans=0
        def DFS(i):
            visited[i]=True
            for v in adj[i]:
                if not visited[v] and isConnected[i][v]:
                    DFS(v)
        for i in range(n):
            if not visited[i]:
                DFS(i)
                ans+=1
        return ans


# Now Using BFS
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        adj=defaultdict(list)
        visited=[False]*n
        for i in range(n):
            for j in range(n):
                if isConnected[i][j]:
                    adj[i].append(j)
                    adj[j].append(i)
        q=deque()
        def BFS(i):
            q.append(i)
            visited[i]=True
            while q:
                cur=q.popleft()
                for v in adj[cur]:
                    if not visited[v]:
                        q.append(v)
                        visited[v]=True
        ans=0
        print
        for i in range(n):
            if not visited[i]:
                ans+=1
                BFS(i)
        return ans