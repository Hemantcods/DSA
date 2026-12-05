class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        t=0
        numChildren+=1
        while numChildren>0:
            candies=12
            adult_c=min(4,numAdults)
            child_c=min(8,numChildren)
            numAdults-=adult_c
            numChildren-=child_c
            candies-=adult_c
            candies-=child_c
            if candies>0:
                numChildren-=candies
            if numChildren<=0:
                break
            t+=5
        return t