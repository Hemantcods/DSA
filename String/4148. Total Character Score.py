class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        mp=defaultdict(int)
        for i in range(len(chars)):
            mp[chars[i]]=limits[i]
        ans=0
        for wrd in word:
            if mp[wrd]:
                ans+=1
                mp[wrd]-=1
        return ans