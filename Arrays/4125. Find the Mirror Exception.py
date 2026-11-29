class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set()
        for num in nums:
            s.add(num)
        for num in nums:
            snum=str(num)
            rev=int(snum[::-1])
            if rev not in s:
                return num
        return -1