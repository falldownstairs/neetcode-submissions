class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        palindromeArray = [[False for i in range(len(s))] for i in range(len(s))]
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                if s[i] == s[j] and (j - i <= 2 or palindromeArray[i + 1][j - 1]):
                    res += 1
                    palindromeArray[i][j] = True
        return res