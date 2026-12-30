class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n=len(arr)
        if n<k:
            return ''
        mp=defaultdict(int)
        for i in range(n):
            mp[arr[i]]+=1
        for i in range(n):
            if mp[arr[i]]==1:
                k-=1
                if k==0:
                    return arr[i]
        return ''