class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashmap = defaultdict(int)
        res = 0
        l = 0
        for r in range(len(s)):
            hashmap[s[r]] += 1
            while max(hashmap.values()) + k < r - l + 1:
                hashmap[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res