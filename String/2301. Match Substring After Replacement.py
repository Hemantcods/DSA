class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m,n=len(s),len(sub)
        mp=defaultdict(set)
        for old,new in mappings:
            mp[old].add(new)
        for i in range(m-n+1):
            c=0
            for j in range(n):
                if s[i+j]==sub[j] or s[i+j] in mp[sub[j]]:
                    c+=1
                else:
                    break
            if c==n:
                return True
        return False