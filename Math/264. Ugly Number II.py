class Solution:
    def nthUglyNumber(self, n: int) -> int:
        arr=[1]*(n+1)
        i2=i3=i5=1
        for  i in  range(2,n+1):
            i2num=arr[i2]*2
            i3num=arr[i3]*3
            i5num=arr[i5]*5
            minUgly=min(i2num,i3num,i5num)
            arr[i]=minUgly
            # update the minimum 
            if i2num==minUgly:
                i2+=1
            if i3num==minUgly:
                i3+=1
            if i5num==minUgly:
                i5+=1
        return arr[n]