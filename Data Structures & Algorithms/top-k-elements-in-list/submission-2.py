class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        minheap = []
        numMap = Counter(nums)
        for num, count in numMap.items():
            if len(minheap) != k:
                heapq.heappush(minheap, (count, num))
            else:
                if count > minheap[0][0]:
                    heapq.heappop(minheap)
                    heapq.heappush(minheap, (count, num))
        return [num for count, num in minheap]
