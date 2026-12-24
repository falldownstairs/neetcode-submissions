class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        combomap = {}
        for word in wordDict:
            combomap[word] = True
        def dfs(curr):
            if curr in combomap:
                return combomap[curr]
            for word in wordDict:
                for i, char in enumerate(word):
                    if i == len(curr) or char != curr[i]:
                        break
                    elif i == len(word) - 1:
                        if dfs(curr[i+1:]):
                            return True
            combomap[curr] = False
            return False
        return dfs(s)
            