class Solution:
    def solve(self, board: List[List[str]]) -> None:
        checked = set()
        ROWS, COLS = len(board), len(board[0])
        def dfs(i, j, visited):
            q = deque()
            q.append([i, j])
            while q:
                for _ in range(len(q)):
                    i, j = q.popleft()
                    # checked.add((i, j))
                    if i < 0 or j < 0 or i == ROWS or j == COLS or (i,j) in visited:
                        continue
                    elif board[i][j] == 'X':
                        continue
                    elif i == 0 or j == 0 or i == ROWS - 1 or j == COLS - 1:
                        return False
                    else:
                        visited.add((i, j))
                        q.append((i + 1, j))
                        q.append((i - 1, j))
                        q.append((i, j + 1))
                        q.append((i, j - 1))
            return True
        for i in range(1, ROWS - 1):
            for j in range(1, COLS - 1):
                if (i, j) not in checked and board[i][j] == 'O':
                    captured = set()
                    if dfs(i, j, captured):
                        for y, x in captured:
                            board[y][x] = 'X'