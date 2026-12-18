class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        count = Counter(s)
        currCounter = {}
        i = 0
        res = []
        for char in s:
            i += 1
            print(i)
            currCounter[char] = currCounter.get(char, 0) + 1
            if currCounter[char] == count[char]:
                currCounter.pop(char)
            if not currCounter:
                res.append(i)
                i = 0
        return res