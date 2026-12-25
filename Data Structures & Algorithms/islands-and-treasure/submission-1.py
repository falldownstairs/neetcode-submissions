class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        q = deque()
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 0:
                    q.append((i, j))
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[i]):
                    continue
                if grid[i][j] == INF or count == 0:
                    grid[i][j] = count
                    q.append((i + 1, j))
                    q.append((i - 1, j))
                    q.append((i, j + 1))
                    q.append((i, j - 1))
            count += 1