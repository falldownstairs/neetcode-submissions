class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = set()
        def dfs(i, j, index):
            if i < 0 or i == ROWS or j < 0 or j == COLS:
                return False
            if board[i][j] != word[index] or (i, j) in visited:
                return False
            if index == len(word) - 1:
                return True
            visited.add((i, j))
            found = dfs(i + 1, j, index + 1) or dfs(i - 1, j, index + 1) or dfs(i, j + 1, index + 1) or dfs(i, j - 1, index + 1)
            visited.remove((i, j))
            return found
        for i in range(ROWS):
            for j in range(COLS):
                if dfs(i, j, 0):
                    return True
        return False