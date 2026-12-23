"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda interval: interval.start)
        prevMax = -float('inf')
        for i in range(len(intervals)):
            if intervals[i].start < prevMax:
                return False
            prevMax = max(prevMax, intervals[i].end)
        return True
