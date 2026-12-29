"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        res = 0
        heap = []
        intervals.sort(key = lambda x : x.start)
        for interval in intervals:
            start, end = interval.start, interval.end
            heapq.heappush(heap, end)
            while heap and heap[0] <= start:
                heapq.heappop(heap)
            res = max(res, len(heap))
        return res