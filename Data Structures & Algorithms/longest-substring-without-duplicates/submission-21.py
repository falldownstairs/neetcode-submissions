class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        currSet = set()
        l, r = 0, 0
        res = 0

        while r < len(s):  
            while s[r] in currSet:
                currSet.remove(s[l])
                l += 1
            currSet.add(s[r])
            res = max(res, r - l + 1)
            r += 1
        return res

        """
        Input: s = "zxyzxyz"
        index 

        currSet = [z, x, y]
        """