class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            big = heapq.heappop_max(stones)
            small = heapq.heappop_max(stones)
            new = big - small
            if new > 0:
                heapq.heappush_max(stones, new)
        if len(stones) > 0: 
            return stones[0]
        else:
            return 0