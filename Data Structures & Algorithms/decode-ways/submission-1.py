class Solution:
    def numDecodings(self, s: str) -> int:
        cache = {len(s): 1}
        def dfs(i):
            if i in cache:
                return cache[i]
            elif s[i] == '0':
                return 0
            res = dfs(i + 1)
            if i < len(s) - 1:
                if (s[i] == '1' or
                   (s[i] == '2' and s[i + 1] in "0123456")):
                    res += dfs(i + 2)
            cache[i] = res
            return res
        return dfs(0)

"""
122 -> 1 2 2, 12 2, 1 22
1221 -> 1 2 2 1, 12 2 1, 1 22 1, 1 2 21, 12 21
12212 -> 1 2 2 1 2, 12 2 1 2, 1 22 2 1, 1 2 22 1, 1 2 2 21, 12 21 2, 12 2 12
"""