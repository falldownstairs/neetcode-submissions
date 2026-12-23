"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        minheap = []
        rooms = 0
        intervals.sort(key=lambda room: room.start)
        for meeting in intervals:
            while minheap and meeting.start >= minheap[0]:
                heapq.heappop(minheap)
            heapq.heappush(minheap, meeting.end)
            rooms = max(rooms, len(minheap))
        return rooms