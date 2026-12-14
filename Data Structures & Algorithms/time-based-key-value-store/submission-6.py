class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        timearr = self.hashmap[key]
        bestIndex = -1
        l, r = 0, len(timearr) - 1
        while l <= r:
            m = (l + r) // 2
            if timearr[m][0] > timestamp:
                r = m - 1
            else:
                bestIndex = max(bestIndex, m)
                l = m + 1
        return "" if bestIndex == -1 else timearr[bestIndex][1]
