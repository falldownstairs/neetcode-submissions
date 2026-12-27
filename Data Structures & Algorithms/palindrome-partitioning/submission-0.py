class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        current = []
        def dfs(index):
            if index == len(s):
                res.append(current.copy())
            for i in range(index + 1, len(s) + 1):
                substr = s[index:i]
                if substr == substr[::-1]:
                    current.append(substr)
                    dfs(i)
                    current.pop()
        dfs(0)
        return res