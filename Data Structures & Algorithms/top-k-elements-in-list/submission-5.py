class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        buckets = [[] for _ in range (len(nums))]
        numMap = Counter(nums)
        for num, count in numMap.items():
            buckets[count-1].append(num)
        i = len(buckets) - 1
        while len(res) < k and i >= 0:
            for num in buckets[i]:
                res.append(num)
            i -= 1
        return res
