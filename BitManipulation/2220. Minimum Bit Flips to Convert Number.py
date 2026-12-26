# Direct Simulation
class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        ans=0
        while start>0 or goal>0:
            start_bit=start&1
            goal_bit=goal&1
            if start_bit!=goal_bit:
                ans+=1
            if start>0:
                start=start>>1
            if goal>0:
                goal=goal>>1
        return ans

# Apply XOR and count its bit 
#
class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        ans=0
        xor=start^goal
        while xor>0:
            ans+=xor&1
            xor>>=1
        return ans