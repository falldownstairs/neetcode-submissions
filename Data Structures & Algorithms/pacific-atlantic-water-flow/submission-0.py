class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        res = []
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set()
        def dfs(i, j, visited, prevH):
            if i < 0 or j < 0 or i == ROWS or j == COLS or (i, j) in visited:
                return
            elif prevH > heights[i][j]:
                return
            else:
                visited.add((i, j))
                dfs(i + 1, j, visited, heights[i][j])
                dfs(i - 1, j, visited, heights[i][j])
                dfs(i, j + 1, visited, heights[i][j])
                dfs(i, j - 1, visited, heights[i][j])

        for i in range(ROWS):
            dfs(i, 0, pac, 0)
            dfs(i, COLS - 1, atl, 0)
        for j in range(COLS):
            dfs(0, j, pac, 0)
            dfs(ROWS - 1, j, atl, 0)


        for i in range(len(heights)):
            for j in range(len(heights[i])):
                if (i, j) in pac and (i, j) in atl:
                    res.append([i, j])
        return res