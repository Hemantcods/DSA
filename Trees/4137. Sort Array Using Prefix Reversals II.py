class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        n = len(nums)
        start = tuple(nums)
        target = tuple(range(n))
        pq = [(0, start)]
        dist = {start: 0}
        def getNgbr(state):
            for k, c in zip(pre, cost):
                newState = state[:k][::-1] + state[k:]
                yield newState, c
        while pq:
            d, state = heapq.heappop(pq)
            if d != dist[state]:
                continue
            if state == target:
                return d
            for nxt, c in getNgbr(state):
                newDis = d + c
                if newDis < dist.get(nxt, float('inf')):
                    dist[nxt] = newDis
                    heapq.heappush(pq, (newDis, nxt))
        return -1
