class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        q = deque()
        tasks = Counter(tasks)
        maxheap = []
        for task, num in tasks.items():
            maxheap.append(num)
        heapq.heapify_max(maxheap)
        t = 0
        while maxheap or q:
            if maxheap:
                val = heapq.heappop_max(maxheap)
                if val > 1:
                    q.append([val - 1, t + n])
            if q:
                if t == q[0][1]:
                    val, time = q.popleft()
                    heapq.heappush_max(maxheap, val)
            t += 1
        return t
