class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        points = [(math.sqrt(x*x + y*y), x, y) for x, y in points]
        for point in points:
            heapq.heappush_max(res, point)
            if len(res) > k:
                heapq.heappop_max(res)
        return [[x, y] for magnitude, x, y in res]
    