class Solution:
    def maxAverageRatio(self, classes: list[list[int]], extraStudents: int) -> float:
        h=[]
        # (increase , index)
        for i in range(len(classes)):
            p,total=classes[i]
            old_score=p/total
            new_score=(p+1)/(total+1)
            increase=new_score-old_score
            heapq.heappush(h,(-1*(increase),i))
        for i in range(extraStudents):
            _, index = heapq.heappop(h)
            classes[index][0]+=1
            classes[index][1]+=1
            p,total=classes[index]
            old_score=p/total
            new_score=(p+1)/(total+1)
            increase=new_score-old_score
            heapq.heappush(h,(-1*(increase),index))
        ans=0
        # claculate the score
        for p,total in classes:
            ans+=(p/total)
        return ans/len(classes)
