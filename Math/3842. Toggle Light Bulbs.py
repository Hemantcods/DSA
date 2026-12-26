class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mp=defaultdict(int)
        for bulb in bulbs:
            mp[bulb]=1-mp[bulb]
        ans=[]
        for bulb in mp.keys():
            if mp[bulb]:
                ans.append(bulb)
        ans.sort()
        return ans
