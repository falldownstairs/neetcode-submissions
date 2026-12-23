class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda pair : pair[0])
        newIntervals = [intervals[0]]
        for i in range(1, len(intervals)):
            if intervals[i][1] < newIntervals[-1][1]:
                newIntervals.pop()
                newIntervals.append(intervals[i])
            elif intervals[i][0] >= newIntervals[-1][1]:
                newIntervals.append(intervals[i])
        return len(intervals) - len(newIntervals)