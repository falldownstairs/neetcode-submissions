class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        #s = string, o = open brackets
        res = []
        def dfs(s, o, c):
            if len(s) == 2 * n:
                res.append(s)
            if o > c and c < n:
                dfs(s + ')', o, c + 1)
            if o < n and c < n:
                dfs(s + '(', o + 1, c)
        dfs("", 0, 0)
        return res
