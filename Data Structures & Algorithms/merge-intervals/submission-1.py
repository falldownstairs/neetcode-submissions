class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda pair: pair[0])
        res = []
        curr = intervals[0]
        for i in range(1, len(intervals)):
            if intervals[i][0] > curr[1]:
                res.append(curr)
                curr = intervals[i]
            else:
                curr[1] = max(curr[1], intervals[i][1])
        res.append(curr)
        return res
            
