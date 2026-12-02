class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # DSU
        n=len(s)
        parent=list(range(n))
        rank=[0]*n
        def find(x):
            if parent[x]!=x:
                parent[x]=find(parent[x])
                return parent[x]
            return parent[x]
        def union(i,j):
            i_p=find(i)
            j_p=find(j)
            if i_p==j_p:
                return
            if rank[i_p]<rank[j_p]:
                parent[i_p]=j_p
            elif rank[i_p]>rank[j_p]:
                parent[j_p]=i_p
            else:
                parent[j_p]=i_p
                rank[i_p]+=1
        for a,b in pairs:
            union(a,b)
        mp=defaultdict(list)
        for i in range(n):
            root=find(i)
            mp[root].append(i)
        s=list(s)
        for root in mp.keys():
            indexes=mp[root]
            char=''
            for idx in indexes:
                char+=s[idx]
            sortedChar=''.join(sorted(char))
            for k in range(len(indexes)):
                idx=indexes[k]
                s[idx]=sortedChar[k]
        return ''.join(s)