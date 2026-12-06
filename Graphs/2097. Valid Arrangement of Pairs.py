class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        # each pair is directed node
        # start --> end
        adj=defaultdict(list)
        inDegree=defaultdict(int)
        outDegree=defaultdict(int)
        for s,e in pairs:
            adj[s].append(e)
            inDegree[e]+=1
            outDegree[s]+=1
        # Start node finding
        startNode=pairs[0][0]
        for x,_ in pairs:
            if outDegree[x]-inDegree[x]==1:
                startNode=x
                break
        # start dfs
        st=[]
        path=[]
        st.append(startNode)
        while st:
            curr=st[-1]
            if adj[curr]:
                ngbr=adj[curr][-1]
                st.append(ngbr)
                adj[curr].pop()
            else:
                path.append(curr)
                st.pop()
        ans=[]
        n=len(path)
        for i in range(n-1,0,-1):
            ans.append([path[i],path[i-1]])
        return ans