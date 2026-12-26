class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        edgeMap = {i:[] for i in range(n)}
        for a, b in edges:
            edgeMap[a].append(b)
            edgeMap[b].append(a)
        res = 0
        def dfs(curr):
            visited.add(curr)
            for connection in edgeMap[curr]:
                if connection in visited:
                    continue
                dfs(connection)
        for i in range(n):
            if i not in visited:
                dfs(i)
                res += 1
        return res
