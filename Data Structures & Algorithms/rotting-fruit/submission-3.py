class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    q.append((i, j))
        if q:
            count -= 1
        while q:
            change = False
            for _ in range(len(q)):
                i, j = q.popleft()
                if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
                    continue
                if grid[i][j] == 1 or count == -1:
                    change = True
                    grid[i][j] = 2
                    q.append((i + 1, j))
                    q.append((i - 1, j))
                    q.append((i, j + 1))
                    q.append((i, j - 1))
            if change:
                count += 1
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    return -1
        return count
        