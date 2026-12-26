class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        connectionMap = {i:[] for i in range(n)}
        for a, b in edges:
            connectionMap[a].append(b)
            connectionMap[b].append(a)
        visited = set()
        def dfs(curr, last):
            if curr in visited:
                return False
            visited.add(curr)
            for node in connectionMap[curr]:
                if node == last:
                    continue
                if not dfs(node, curr):
                    return False
            return True
        return dfs(0, None) and len(visited) == n